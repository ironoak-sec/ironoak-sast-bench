package com.acme.plugins

import java.io.File
import java.io.InputStream
import java.util.zip.ZipInputStream

class PluginZipSafeExtractor {
    fun unpack(archiveStream: InputStream, destDir: File) {
        val canonicalDest = destDir.canonicalFile
        ZipInputStream(archiveStream).use { zis ->
            var entry = zis.nextEntry
            while (entry != null) {
                val outFile = File(canonicalDest, entry.name).canonicalFile
                if (!outFile.path.startsWith(canonicalDest.path + File.separator)) {
                    throw SecurityException("ZipSlip entry blocked: ${entry.name}")
                }
                if (!entry.isDirectory) {
                    outFile.parentFile?.mkdirs()
                    outFile.writeBytes(zis.readBytes())
                }
                entry = zis.nextEntry
            }
        }
    }
}
