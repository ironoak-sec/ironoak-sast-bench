package com.acme.notify

import android.app.PendingIntent
import android.content.Context
import android.content.Intent

class NotificationIntentSafeBuilder {
    fun buildReplyIntent(context: Context, receiverClass: Class<*>) : PendingIntent {
        val explicitIntent = Intent(context, receiverClass)
        return PendingIntent.getBroadcast(context, 0, explicitIntent, PendingIntent.FLAG_IMMUTABLE)
    }
}
