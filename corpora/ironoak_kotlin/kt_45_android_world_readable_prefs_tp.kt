package com.acme.mobile

import android.content.Context

class PreferencesTokenStore(private val context: Context) {
    @Suppress("DEPRECATION")
    fun saveSessionToken(token: String) {
        val prefs = context.getSharedPreferences("auth_state", Context.MODE_WORLD_READABLE)
        prefs.edit().putString("session_token", token).apply()
    }
}
