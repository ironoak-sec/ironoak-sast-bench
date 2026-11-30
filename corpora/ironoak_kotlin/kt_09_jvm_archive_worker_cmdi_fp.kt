package com.acme.backup

class ArchiveSafeWorker {
    private val slugPattern = Regex("^[a-z0-9-]{2,40}$")

    fun bundleTenant(tenantSlug: String): Int {
        require(slugPattern.matches(tenantSlug)) { "Unsafe tenant slug" }
        val process = ProcessBuilder(
            "tar", "-czf", "/var/backups/$tenantSlug.tar.gz",
            "-C", "/var/tenants", "--", tenantSlug
        ).start()
        return process.waitFor()
    }
}
