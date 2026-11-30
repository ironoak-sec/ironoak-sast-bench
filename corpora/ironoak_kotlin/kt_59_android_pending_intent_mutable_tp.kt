package com.acme.notify

import android.app.PendingIntent
import android.content.Context
import android.content.Intent

class NotificationIntentBuilder {
    fun buildReplyIntent(context: Context): PendingIntent {
        val implicitIntent = Intent("com.acme.ACTION_QUICK_REPLY")
        return PendingIntent.getBroadcast(context, 0, implicitIntent, PendingIntent.FLAG_MUTABLE)
    }
}
