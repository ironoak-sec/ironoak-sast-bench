package com.acme.directory

import javax.naming.directory.DirContext
import javax.naming.directory.SearchControls

class EmployeeDirectorySafeLookup(private val ctx: DirContext) {
    private val uidPattern = Regex("^[a-zA-Z0-9._-]{1,40}$")

    fun findEmployee(uid: String): List<String> {
        require(uidPattern.matches(uid)) { "Invalid LDAP uid" }
        val results = ctx.search(
            "ou=staff,dc=acme,dc=com",
            "(&(objectClass=person)(uid={0}))",
            arrayOf<Any>(uid),
            SearchControls()
        )
        val names = mutableListOf<String>()
        while (results.hasMore()) {
            names.add(results.next().name)
        }
        return names
    }
}
