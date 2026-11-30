package com.acme.mobile

import android.content.BroadcastReceiver
import android.content.Context
import android.content.IntentFilter

class SyncReceiverSafeRegistrar {
    fun register(context: Context, receiver: BroadcastReceiver) {
        val filter = IntentFilter("com.acme.INTERNAL_WIPE_CACHE")
        context.registerReceiver(receiver, filter, Context.RECEIVER_NOT_EXPORTED)
    }
}
