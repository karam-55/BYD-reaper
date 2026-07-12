package com.byd.arabicvoiceassistant

import android.Manifest
import android.content.Intent
import android.content.pm.PackageManager
import android.os.Build
import android.os.Bundle
import android.widget.Button
import android.widget.TextView
import androidx.appcompat.app.AppCompatActivity
import androidx.core.app.ActivityCompat
import androidx.core.content.ContextCompat
import androidx.localbroadcastmanager.content.LocalBroadcastManager

class MainActivity : AppCompatActivity() {

    private lateinit var tvStatus: TextView
    private lateinit var tvCommand: TextView
    private lateinit var btnToggle: Button
    private lateinit var btnTest: Button
    private var isRunning = false

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        tvStatus = findViewById(R.id.tvStatus)
        tvCommand = findViewById(R.id.tvCommand)
        btnToggle = findViewById(R.id.btnToggle)
        btnTest = findViewById(R.id.btnTest)

        btnToggle.setOnClickListener {
            if (isRunning) {
                stopAssistant()
            } else {
                startAssistant()
            }
        }

        btnTest.setOnClickListener {
            LocalBroadcastManager.getInstance(this).sendBroadcast(Intent(VoiceAssistantService.ACTION_MANUAL_WAKE))
            tvStatus.text = getString(R.string.listening)
            tvCommand.text = ""
        }

        requestPermissions()

        if (intent?.getBooleanExtra("auto_start", false) == true) {
            startAssistant()
        }
        if (intent?.getBooleanExtra("trigger_wake", false) == true) {
            LocalBroadcastManager.getInstance(this).sendBroadcast(Intent(VoiceAssistantService.ACTION_MANUAL_WAKE))
        }
    }

    override fun onNewIntent(intent: Intent?) {
        super.onNewIntent(intent)
        if (intent?.getBooleanExtra("auto_start", false) == true) {
            startAssistant()
        }
        if (intent?.getBooleanExtra("trigger_wake", false) == true) {
            LocalBroadcastManager.getInstance(this).sendBroadcast(Intent(VoiceAssistantService.ACTION_MANUAL_WAKE))
        }
    }

    private fun requestPermissions() {
        val permissions = mutableListOf(Manifest.permission.RECORD_AUDIO)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.P) {
            permissions.add(Manifest.permission.FOREGROUND_SERVICE)
        }

        val needed = permissions.filter {
            ContextCompat.checkSelfPermission(this, it) != PackageManager.PERMISSION_GRANTED
        }

        if (needed.isNotEmpty()) {
            ActivityCompat.requestPermissions(this, needed.toTypedArray(), 100)
        }
    }

    private fun startAssistant() {
        val intent = Intent(this, VoiceAssistantService::class.java)
        // Enable simulation mode if no BYD vehicle is connected (for testing on any Android device)
        intent.putExtra("simulation_mode", true)
        ContextCompat.startForegroundService(this, intent)
        isRunning = true
        btnToggle.text = getString(R.string.stop_assistant)
        tvStatus.text = getString(R.string.listening)
    }

    private fun stopAssistant() {
        stopService(Intent(this, VoiceAssistantService::class.java))
        isRunning = false
        btnToggle.text = getString(R.string.start_assistant)
        tvStatus.text = getString(R.string.say_command)
    }

    override fun onDestroy() {
        super.onDestroy()
        if (isRunning) stopAssistant()
    }
}
