package com.bydcontrol.car

import android.os.Bundle
import android.os.Build
import androidx.appcompat.app.AppCompatActivity
import android.widget.TextView
import android.widget.Button
import android.widget.EditText
import android.content.Intent

/**
 * BYD Car Control App - Main Activity
 * الواجهة الرئيسية لتطبيق السيارة
 */
class MainActivity : AppCompatActivity() {

    private lateinit var statusText: TextView
    private lateinit var serverUrlInput: EditText
    private lateinit var deviceTokenInput: EditText
    private lateinit var connectButton: Button

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        statusText = findViewById(R.id.statusText)
        serverUrlInput = findViewById(R.id.serverUrlInput)
        deviceTokenInput = findViewById(R.id.deviceTokenInput)
        connectButton = findViewById(R.id.connectButton)

        // Load saved settings
        val prefs = getSharedPreferences("byd_control", MODE_PRIVATE)
        serverUrlInput.setText(prefs.getString("server_url", "http://YOUR_SERVER_IP:3000"))
        deviceTokenInput.setText(prefs.getString("device_token", ""))

        connectButton.setOnClickListener {
            val serverUrl = serverUrlInput.text.toString().trim()
            val deviceToken = deviceTokenInput.text.toString().trim()

            if (serverUrl.isEmpty() || deviceToken.isEmpty()) {
                statusText.text = "الرجاء إدخال جميع البيانات"
                return@setOnClickListener
            }

            // Save settings
            prefs.edit()
                .putString("server_url", serverUrl)
                .putString("device_token", deviceToken)
                .apply()

            // Start service
            val serviceIntent = Intent(this, CarControlService::class.java).apply {
                putExtra("server_url", serverUrl)
                putExtra("device_token", deviceToken)
            }
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                startForegroundService(serviceIntent)
            } else {
                startService(serviceIntent)
            }

            statusText.text = "جاري الاتصال بالسيرفر..."
        }

        // Check if service is running
        if (prefs.getBoolean("service_running", false)) {
            statusText.text = "الخدمة تعمل في الخلفية"
        }
    }
}
