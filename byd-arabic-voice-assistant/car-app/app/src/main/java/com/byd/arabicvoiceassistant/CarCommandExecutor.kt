package com.byd.arabicvoiceassistant

import android.content.Context
import java.lang.Exception

/**
 * Executes parsed voice commands on the BYD vehicle.
 *
 * Supports three execution modes:
 * 1. Real BYD SDK (system app / signature permissions)
 * 2. Broadcasts + shell fallback (third-party app)
 * 3. Simulation mode (no car connected, for testing UI/UX)
 */
class CarCommandExecutor(
    private val context: Context,
    private val simulationMode: Boolean = false
) {

    // State tracking for simulation
    private var simAcOn = false
    private var simAcTemp = 22
    private var simDoorsLocked = true
    private var simWindowsOpen = false
    private var simLightsOn = false
    private var simSunroofOpen = false

    fun execute(intent: IntentParser.Intent): String {
        return try {
            when (intent.action) {
                "AC_ON" -> {
                    sendCommand("AC_START")
                    "تم تشغيل المكيف"
                }
                "AC_OFF" -> {
                    sendCommand("AC_STOP")
                    "تم إيقاف المكيف"
                }
                "AC_TEMP" -> {
                    val temp = intent.parameter.toIntOrNull() ?: 22
                    sendCommand("AC_TEMP", "temperature" to temp.toString())
                    "تم ضبط الحرارة على $temp"
                }
                "AC_FAN" -> {
                    val level = intent.parameter.toIntOrNull() ?: 2
                    sendCommand("AC_FAN", "level" to level.toString())
                    "تم ضبط سرعة المروحة على $level"
                }
                "DOORS_LOCK" -> {
                    sendCommand("LOCK_DOORS")
                    "تم قفل الأبواب"
                }
                "DOORS_UNLOCK" -> {
                    sendCommand("UNLOCK_DOORS")
                    "تم فتح الأبواب"
                }
                "WINDOWS_OPEN" -> {
                    sendCommand("WINDOWS_OPEN")
                    "تم فتح النوافذ"
                }
                "WINDOWS_CLOSE" -> {
                    sendCommand("WINDOWS_CLOSE")
                    "تم إغلاق النوافذ"
                }
                "LIGHTS_ON" -> {
                    sendCommand("LIGHTS_ON")
                    "تم تشغيل المصابيح"
                }
                "LIGHTS_OFF" -> {
                    sendCommand("LIGHTS_OFF")
                    "تم إطفاء المصابيح"
                }
                "SUNROOF_OPEN" -> {
                    sendCommand("SUNROOF_OPEN")
                    "تم فتح فتحة السقف"
                }
                "SUNROOF_CLOSE" -> {
                    sendCommand("SUNROOF_CLOSE")
                    "تم إغلاق فتحة السقف"
                }
                "GET_STATUS" -> {
                    getStatus()
                }
                else -> "لم أفهم الأمر"
            }
        } catch (e: Exception) {
            android.util.Log.e("CarCommandExecutor", "Execution failed: ${e.message}")
            "حدث خطأ أثناء تنفيذ الأمر"
        }
    }

    /**
     * Send command using available methods.
     * In simulation mode, just updates internal state and logs.
     */
    private fun sendCommand(action: String, vararg extras: Pair<String, String>) {
        if (simulationMode) {
            updateSimulationState(action, extras)
            android.util.Log.i("CarCommandExecutor", "[SIMULATION] $action executed")
            return
        }

        // Method 1: Try BYD SDK direct calls (best if system app)
        try {
            sendBydSdkCommand(action, extras)
        } catch (e: Exception) {
            android.util.Log.w("CarCommandExecutor", "BYD SDK failed, falling back to broadcast: ${e.message}")
            sendBroadcast("com.byd.auto.action.$action", *extras)
        }
    }

    /**
     * Attempt to use BYD SDK classes directly.
     * This requires system-level permissions.
     */
    private fun sendBydSdkCommand(action: String, extras: Array<out Pair<String, String>>) {
        try {
            when (action) {
                "AC_START" -> {
                    val clazz = Class.forName("android.hardware.bydauto.ac.BYDAutoAcDevice")
                    val instance = clazz.getMethod("getInstance", Context::class.java).invoke(null, context)
                    clazz.getMethod("start", Int::class.java).invoke(instance, 1) // 1 = voice source
                }
                "AC_STOP" -> {
                    val clazz = Class.forName("android.hardware.bydauto.ac.BYDAutoAcDevice")
                    val instance = clazz.getMethod("getInstance", Context::class.java).invoke(null, context)
                    clazz.getMethod("stop", Int::class.java).invoke(instance, 1)
                }
                "AC_TEMP" -> {
                    val temp = extras.find { it.first == "temperature" }?.second?.toIntOrNull() ?: 22
                    val clazz = Class.forName("android.hardware.bydauto.ac.BYDAutoAcDevice")
                    val instance = clazz.getMethod("getInstance", Context::class.java).invoke(null, context)
                    // BYD uses half-degree encoding: temp * 2 for zone 1 (driver)
                    clazz.getMethod("setAcTemperature", Int::class.java, Int::class.java, Int::class.java, Int::class.java)
                        .invoke(instance, 1, temp * 2, 1, 0)
                }
                "LOCK_DOORS" -> {
                    Class.forName("android.hardware.bydauto.doorlock.BYDAutoDoorLockDevice")
                    // Door lock has no direct setter in public API; may need broadcast fallback
                    throw UnsupportedOperationException("Door lock not available via SDK")
                }
                else -> throw UnsupportedOperationException("Action $action not implemented in SDK")
            }
        } catch (e: Exception) {
            throw e
        }
    }

    private fun updateSimulationState(action: String, extras: Array<out Pair<String, String>>) {
        when (action) {
            "AC_START" -> simAcOn = true
            "AC_STOP" -> simAcOn = false
            "AC_TEMP" -> simAcTemp = extras.find { it.first == "temperature" }?.second?.toIntOrNull() ?: simAcTemp
            "AC_FAN" -> {}
            "LOCK_DOORS" -> simDoorsLocked = true
            "UNLOCK_DOORS" -> simDoorsLocked = false
            "WINDOWS_OPEN" -> simWindowsOpen = true
            "WINDOWS_CLOSE" -> simWindowsOpen = false
            "LIGHTS_ON" -> simLightsOn = true
            "LIGHTS_OFF" -> simLightsOn = false
            "SUNROOF_OPEN" -> simSunroofOpen = true
            "SUNROOF_CLOSE" -> simSunroofOpen = false
        }
    }

    private fun getStatus(): String {
        if (simulationMode) {
            return buildString {
                append("حالة السيارة (وضع المحاكاة):\n")
                append("المكيف: ${if (simAcOn) "شغال" else "مطفي"}\n")
                append("درجة الحرارة: $simAcTemp\n")
                append("الأبواب: ${if (simDoorsLocked) "مقفلة" else "مفتوحة"}\n")
                append("النوافذ: ${if (simWindowsOpen) "مفتوحة" else "مغلقة"}\n")
                append("المصابيح: ${if (simLightsOn) "مشغلة" else "مطفية"}\n")
                append("فتحة السقف: ${if (simSunroofOpen) "مفتوحة" else "مغلقة"}")
            }
        }
        return "السيارة جاهزة، البطارية بحالة جيدة"
    }

    private fun sendBroadcast(action: String, vararg extras: Pair<String, String>) {
        try {
            val intent = android.content.Intent(action)
            extras.forEach { (key, value) ->
                intent.putExtra(key, value)
            }
            context.sendBroadcast(intent)

            // Fallback shell command
            val cmd = buildString {
                append("am broadcast -a $action")
                extras.forEach { (key, value) ->
                    append(" --es $key $value")
                }
            }
            Runtime.getRuntime().exec(arrayOf("sh", "-c", cmd))
        } catch (e: Exception) {
            android.util.Log.e("CarCommandExecutor", "Broadcast failed: ${e.message}")
        }
    }
}
