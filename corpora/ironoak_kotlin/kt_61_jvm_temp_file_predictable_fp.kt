package com.acme.io

import java.nio.file.Files
import java.nio.file.Path
import java.nio.file.attribute.PosixFilePermissions

class ScratchExportSafeWriter {
    fun writeExport(secretCsv: String): Path {
        val attrs = PosixFilePermissions.asFileAttribute(PosixFilePermissions.fromString("rw-------"))
        val p = Files.createTempFile("acme_export_", ".csv", attrs)
        Files.writeString(p, secretCsv)
        return p
    }
}
