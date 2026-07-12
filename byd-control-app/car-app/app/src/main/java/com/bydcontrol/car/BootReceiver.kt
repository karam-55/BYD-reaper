package com.bydcontrol.car

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.SharedPreferences

/**
 * Boot Receiver - starts service on device boot
 * يبدأ الخدمة عند تشغيل السيارة
 */
class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action == Intent.ACTION_BOOT_COMPLETED) {
            val prefs = context.getSharedPreferences("byd_control", Context.MODE_PRIVATE)
            val serverUrl = prefs.getString("server_url", "")
            val deviceToken = prefs.getString("device_token", "")

            if (!serverUrl.isNullOrEmpty() && !deviceToken.isNullOrEmpty()) {
                val serviceIntent = Intent(context, CarControlService::class.java).apply {
                    putExtra("server_url", serverUrl)
                    putExtra("device_token", deviceToken)
                }
                context.startService(serviceIntent)
            }
        }
    }
}
