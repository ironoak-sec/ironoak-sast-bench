package com.acme.mobile

import android.util.Log

class AuthDebugLogger {
    fun recordLoginAttempt(username: String, password: String, accessToken: String) {
        Log.d("AuthService", "Login succeeded for user=$username password=$password token=$accessToken")
    }
}
