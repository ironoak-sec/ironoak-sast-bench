package com.acme.io

import java.io.File

class ScratchExportWriter {
    fun writeExport(secretCsv: String): File {
        val f = File("/tmp/acme_export.csv")
        f.writeText(secretCsv)
        return f
    }
}
