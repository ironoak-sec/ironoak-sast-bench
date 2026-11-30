package com.acme.backup

class ArchiveWorker {
    fun bundleTenant(tenantSlug: String): Int {
        val command = "tar -czf /var/backups/$tenantSlug.tar.gz /var/tenants/$tenantSlug"
        val process = ProcessBuilder("bash", "-c", command).start()
        return process.waitFor()
    }
}
