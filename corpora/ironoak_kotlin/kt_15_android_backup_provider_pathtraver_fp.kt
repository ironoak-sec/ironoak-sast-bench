package com.acme.mobile

import android.content.Context
import android.content.Intent
import java.io.File

class BackupFileSafeLoader(private val context: Context) {
    fun readBackup(intent: Intent): String {
        val relative = intent.getStringExtra("backup_file") ?: "latest.txt"
        val base = context.filesDir.canonicalFile
        val candidate = File(base, relative).canonicalFile
        require(candidate.path.startsWith(base.path + File.separator)) { "Blocked traversal" }
        return candidate.readText()
    }
}
