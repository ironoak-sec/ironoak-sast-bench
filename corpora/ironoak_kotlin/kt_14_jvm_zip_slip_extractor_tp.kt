package com.acme.plugins

import java.io.File
import java.io.InputStream
import java.util.zip.ZipInputStream

class PluginZipExtractor {
    fun unpack(archiveStream: InputStream, destDir: File) {
        ZipInputStream(archiveStream).use { zis ->
            var entry = zis.nextEntry
            while (entry != null) {
                val outFile = File(destDir, entry.name)
                if (!entry.isDirectory) {
                    outFile.parentFile?.mkdirs()
                    outFile.writeBytes(zis.readBytes())
                }
                entry = zis.nextEntry
            }
        }
    }
}
