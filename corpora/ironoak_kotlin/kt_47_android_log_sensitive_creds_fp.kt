package com.acme.mobile

import android.util.Log

class AuthSafeLogger {
    fun recordLoginAttempt(userId: Long) {
        Log.i("AuthService", "Login succeeded for userId=$userId")
    }
}
