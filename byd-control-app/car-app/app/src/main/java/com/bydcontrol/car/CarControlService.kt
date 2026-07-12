package com.bydcontrol.car

import android.app.Service
import android.content.Intent
import android.os.Build
import android.os.IBinder
import android.os.PowerManager
import android.content.Context
import android.location.Location
import android.location.LocationManager
import org.java_websocket.client.WebSocketClient
import org.java_websocket.handshake.ServerHandshake
import org.json.JSONObject
import org.json.JSONArray
import java.net.URI
import java.util.Timer
import java.util.TimerTask
import kotlin.concurrent.thread

/**
 * BYD Car Control Service
 * خدمة التحكم بالسيارة - تعمل في الخلفية
 * تتصل بالسيرفر الخاص وتستقبل الأوامر
 */
class CarControlService : Service() {

    private var webSocketClient: CarWebSocketClient? = null
    private var wakeLock: PowerManager.WakeLock? = null
    private var statusTimer: Timer? = null
    private var serverUrl: String = ""
    private var deviceToken: String = ""
    private var authToken: String = ""
    private var vehicleId: Int = 0

    companion object {
        const val STATUS_INTERVAL = 30000L // 30 seconds
    }

    override fun onCreate() {
        super.onCreate()

        // Keep CPU running
        val powerManager = getSystemService(Context.POWER_SERVICE) as PowerManager
        wakeLock = powerManager.newWakeLock(
            PowerManager.PARTIAL_WAKE_LOCK,
            "BYDControl::CarService"
        )
        wakeLock?.acquire()
    }

    override fun onStartCommand(intent: Intent?, flags: Int, startId: Int): Int {
        if (intent != null) {
            serverUrl = intent.getStringExtra("server_url") ?: ""
            deviceToken = intent.getStringExtra("device_token") ?: ""
        }

        if (serverUrl.isNotEmpty() && deviceToken.isNotEmpty()) {
            // Login first, then connect WebSocket
            thread {
                loginAndConnect()
            }
        }

        return START_STICKY
    }

    /**
     * Login with device token and connect to WebSocket
     */
    private fun loginAndConnect() {
        try {
            // Step 1: Login with device token
            val loginUrl = serverUrl + "/api/device/login"
            val loginPayload = JSONObject().apply {
                put("deviceToken", deviceToken)
            }

            // Use HttpURLConnection for login
            val url = java.net.URL(loginUrl)
            val conn = url.openConnection() as java.net.HttpURLConnection
            conn.requestMethod = "POST"
            conn.setRequestProperty("Content-Type", "application/json")
            conn.doOutput = true
            conn.outputStream.write(loginPayload.toString().toByteArray())

            val responseCode = conn.responseCode
            if (responseCode == 200) {
                val response = conn.inputStream.bufferedReader().use { it.readText() }
                val json = JSONObject(response)
                if (json.getBoolean("success")) {
                    authToken = json.getString("token")
                    val vehicle = json.getJSONObject("vehicle")
                    vehicleId = vehicle.getInt("id")

                    // Save to prefs
                    getSharedPreferences("byd_control", MODE_PRIVATE).edit()
                        .putString("auth_token", authToken)
                        .putInt("vehicle_id", vehicleId)
                        .putBoolean("service_running", true)
                        .apply()

                    // Step 2: Connect WebSocket
                    connectWebSocket()
                }
            }
            conn.disconnect()
        } catch (e: Exception) {
            android.util.Log.e("BYDControl", "Login failed: ${e.message}")
            // Retry after 10 seconds
            Thread.sleep(10000)
            loginAndConnect()
        }
    }

    /**
     * Connect to WebSocket server
     */
    private fun connectWebSocket() {
        try {
            // Convert HTTP to WS
            val wsUrl = serverUrl.replace("http://", "ws://").replace("https://", "wss://")
            val uri = URI("$wsUrl/ws?token=$authToken&type=car&vehicleId=$vehicleId")

            webSocketClient = CarWebSocketClient(uri, this)
            webSocketClient?.connect()
        } catch (e: Exception) {
            android.util.Log.e("BYDControl", "WebSocket connect failed: ${e.message}")
        }
    }

    /**
     * Start sending periodic status updates
     */
    private fun startStatusUpdates() {
        statusTimer?.cancel()
        statusTimer = Timer()
        statusTimer?.scheduleAtFixedRate(object : TimerTask() {
            override fun run() {
                sendStatusUpdate()
            }
        }, 0, STATUS_INTERVAL)
    }

    /**
     * Send vehicle status to server
     */
    private fun sendStatusUpdate() {
        try {
            val status = collectVehicleStatus()
            val msg = JSONObject().apply {
                put("type", "status_update")
                put("data", status)
            }
            webSocketClient?.send(msg.toString())
        } catch (e: Exception) {
            android.util.Log.e("BYDControl", "Status update failed: ${e.message}")
        }
    }

    /**
     * Collect vehicle status using BYD system APIs
     */
    private fun collectVehicleStatus(): JSONObject {
        val status = JSONObject()

        try {
            // GPS Location
            val locationManager = getSystemService(Context.LOCATION_SERVICE) as LocationManager
            val lastLocation = locationManager.getLastKnownLocation(LocationManager.GPS_PROVIDER)
            if (lastLocation != null) {
                status.put("latitude", lastLocation.latitude)
                status.put("longitude", lastLocation.longitude)
                status.put("speed", lastLocation.speed)
            }

            // BYD Vehicle Data via system service
            // This uses BYD's internal auto service
            val bydData = getBydVehicleData()
            status.put("batteryLevel", bydData.optDouble("batteryLevel", 0.0))
            status.put("batteryRange", bydData.optDouble("batteryRange", 0.0))
            status.put("isLocked", bydData.optBoolean("isLocked", true))
            status.put("acOn", bydData.optBoolean("acOn", false))
            status.put("acTemperature", bydData.optDouble("acTemperature", 22.0))
            status.put("odometer", bydData.optDouble("odometer", 0.0))
            status.put("chargingStatus", bydData.optString("chargingStatus", "unknown"))

        } catch (e: Exception) {
            android.util.Log.e("BYDControl", "Status collection failed: ${e.message}")
        }

        return status
    }

    /**
     * Get BYD vehicle data using system service
     * This accesses BYD internal APIs (com.byd.autoservice)
     */
    private fun getBydVehicleData(): JSONObject {
        val data = JSONObject()

        try {
            // Method 1: Via BYD Auto Service (system service)
            // The service "autoservice" provides vehicle data
            // This works on DiLink because BYD grants BYDAUTO_* permissions

            // Method 2: Via system properties
            val batteryLevel = getBydSystemProperty("byd.auto.battery.level")
            val batteryRange = getBydSystemProperty("byd.auto.battery.range")
            val isLocked = getBydSystemProperty("byd.auto.door.locked")
            val acOn = getBydSystemProperty("byd.auto.ac.on")
            val acTemp = getBydSystemProperty("byd.auto.ac.temperature")

            if (batteryLevel.isNotEmpty()) data.put("batteryLevel", batteryLevel.toDouble())
            if (batteryRange.isNotEmpty()) data.put("batteryRange", batteryRange.toDouble())
            if (isLocked.isNotEmpty()) data.put("isLocked", isLocked == "1" || isLocked == "true")
            if (acOn.isNotEmpty()) data.put("acOn", acOn == "1" || acOn == "true")
            if (acTemp.isNotEmpty()) data.put("acTemperature", acTemp.toDouble())

            // Method 3: Via BYD content provider (if available)
            // content://com.byd.auto.provider/battery
            // This requires more research per firmware version

        } catch (e: Exception) {
            android.util.Log.e("BYDControl", "BYD data collection failed: ${e.message}")
        }

        return data
    }

    /**
     * Get BYD system property
     */
    private fun getBydSystemProperty(key: String): String {
        return try {
            val process = Runtime.getRuntime().exec(arrayOf("getprop", key))
            val result = process.inputStream.bufferedReader().use { it.readText().trim() }
            result
        } catch (e: Exception) {
            ""
        }
    }

    /**
     * Execute a command received from mobile
     */
    fun executeCommand(command: String, parameters: JSONObject): JSONObject {
        val result = JSONObject()

        try {
            when (command) {
                "lock" -> {
                    // Lock doors via BYD API
                    executeBydCommand("lock_doors")
                    result.put("success", true)
                    result.put("message", "تم قفل الأبواب")
                }
                "unlock" -> {
                    // Unlock doors via BYD API
                    executeBydCommand("unlock_doors")
                    result.put("success", true)
                    result.put("message", "تم فتح الأبواب")
                }
                "ac_start" -> {
                    val temp = parameters.optDouble("temperature", 22.0)
                    executeBydCommand("start_ac", temp)
                    result.put("success", true)
                    result.put("message", "تم تشغيل المكيف")
                }
                "ac_stop" -> {
                    executeBydCommand("stop_ac")
                    result.put("success", true)
                    result.put("message", "تم إيقاف المكيف")
                }
                "find_car" -> {
                    executeBydCommand("find_car")
                    result.put("success", true)
                    result.put("message", "تم تفعيل إشارة السيارة")
                }
                "get_status" -> {
                    val status = collectVehicleStatus()
                    result.put("success", true)
                    result.put("data", status)
                }
                else -> {
                    result.put("success", false)
                    result.put("error", "أمر غير معروف: $command")
                }
            }
        } catch (e: Exception) {
            result.put("success", false)
            result.put("error", e.message)
        }

        return result
    }

    /**
     * Execute BYD system command
     * Uses ADB broadcast or direct API calls
     */
    private fun executeBydCommand(action: String, param: Double? = null) {
        try {
            // Method 1: Via broadcast (works on DiLink)
            val broadcastCmd = when (action) {
                "lock_doors" -> "am broadcast -a com.byd.auto.action.LOCK_DOORS"
                "unlock_doors" -> "am broadcast -a com.byd.auto.action.UNLOCK_DOORS"
                "start_ac" -> "am broadcast -a com.byd.auto.action.AC_START --ei temperature ${param?.toInt() ?: 22}"
                "stop_ac" -> "am broadcast -a com.byd.auto.action.AC_STOP"
                "find_car" -> "am broadcast -a com.byd.auto.action.FIND_CAR"
                else -> ""
            }

            if (broadcastCmd.isNotEmpty()) {
                Runtime.getRuntime().exec(arrayOf("sh", "-c", broadcastCmd))
            }

            // Method 2: Via BYD Auto Service (if broadcast doesn't work)
            // service call autoservice <method_id> ...

        } catch (e: Exception) {
            android.util.Log.e("BYDControl", "Command execution failed: ${e.message}")
        }
    }

    /**
     * Called when WebSocket connects
     */
    fun onWebSocketConnected() {
        android.util.Log.i("BYDControl", "Connected to server")
        startStatusUpdates()
    }

    /**
     * Called when WebSocket disconnects
     */
    fun onWebSocketDisconnected() {
        android.util.Log.i("BYDControl", "Disconnected from server")
        statusTimer?.cancel()

        // Reconnect after 5 seconds
        Thread.sleep(5000)
        connectWebSocket()
    }

    /**
     * Called when a message is received
     */
    fun onWebSocketMessage(message: String) {
        try {
            val msg = JSONObject(message)

            when (msg.getString("type")) {
                "connected" -> {
                    android.util.Log.i("BYDControl", "Server: ${msg.getString("message")}")
                }
                "command" -> {
                    val commandId = msg.getInt("commandId")
                    val command = msg.getString("command")
                    val parameters = msg.optJSONObject("parameters") ?: JSONObject()

                    android.util.Log.i("BYDControl", "Command received: $command")

                    // Execute command
                    val result = executeCommand(command, parameters)

                    // Send result back
                    val resultMsg = JSONObject().apply {
                        put("type", "command_result")
                        put("commandId", commandId)
                        put("success", result.optBoolean("success"))
                        if (result.has("data")) put("result", result.get("data"))
                        if (result.has("error")) put("error", result.get("error"))
                        if (result.has("message")) put("result", result.get("message"))
                    }
                    webSocketClient?.send(resultMsg.toString())
                }
                "pong" -> {
                    // Heartbeat response
                }
            }
        } catch (e: Exception) {
            android.util.Log.e("BYDControl", "Message handling failed: ${e.message}")
        }
    }

    override fun onDestroy() {
        super.onDestroy()
        statusTimer?.cancel()
        webSocketClient?.close()
        wakeLock?.release()

        getSharedPreferences("byd_control", MODE_PRIVATE).edit()
            .putBoolean("service_running", false)
            .apply()
    }

    override fun onBind(intent: Intent?): IBinder? = null
}

/**
 * WebSocket Client for car
 */
class CarWebSocketClient(
    uri: URI,
    private val service: CarControlService
) : WebSocketClient(uri) {

    override fun onOpen(handshakedata: ServerHandshake?) {
        service.onWebSocketConnected()
    }

    override fun onMessage(message: String?) {
        if (message != null) {
            service.onWebSocketMessage(message)
        }
    }

    override fun onClose(code: Int, reason: String?, remote: Boolean) {
        service.onWebSocketDisconnected()
    }

    override fun onError(ex: Exception?) {
        android.util.Log.e("BYDControl", "WebSocket error: ${ex?.message}")
    }
}
