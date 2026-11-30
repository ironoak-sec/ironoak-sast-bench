package com.acme.directory

import javax.naming.directory.DirContext
import javax.naming.directory.SearchControls

class EmployeeDirectoryLookup(private val ctx: DirContext) {
    fun findEmployee(uid: String): List<String> {
        val filter = "(&(objectClass=person)(uid=$uid))"
        val results = ctx.search("ou=staff,dc=acme,dc=com", filter, SearchControls())
        val names = mutableListOf<String>()
        while (results.hasMore()) {
            names.add(results.next().name)
        }
        return names
    }
}
