package com.acme.mobile

import android.content.Context
import android.content.Intent
import java.io.File

class BackupFileLoader(private val context: Context) {
    fun readBackup(intent: Intent): String {
        val relative = intent.getStringExtra("backup_file") ?: "latest.txt"
        val file = File(context.filesDir, relative)
        return file.readText()
    }
}
