package com.acme.notes

import android.database.sqlite.SQLiteDatabase

class NotesSafeRepository(private val db: SQLiteDatabase) {
    fun searchByTag(userTag: String): List<String> {
        val cursor = db.rawQuery(
            "SELECT title FROM notes WHERE tag = ? AND deleted = 0",
            arrayOf(userTag)
        )
        val titles = mutableListOf<String>()
        cursor.use {
            while (it.moveToNext()) {
                titles.add(it.getString(0))
            }
        }
        return titles
    }
}
