package com.acme.notes

import android.database.sqlite.SQLiteDatabase

class NotesRepository(private val db: SQLiteDatabase) {
    fun searchByTag(userTag: String): List<String> {
        val cursor = db.rawQuery(
            "SELECT title FROM notes WHERE tag = '$userTag' AND deleted = 0",
            null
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
