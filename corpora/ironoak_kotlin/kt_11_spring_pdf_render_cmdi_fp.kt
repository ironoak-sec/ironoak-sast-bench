package com.acme.reports

import org.springframework.stereotype.Service
import java.io.File

@Service
class PdfRenderSafeService {
    private val invoiceIdPattern = Regex("^INV-[0-9]{6,10}$")

    fun renderInvoice(invoiceRef: String): ByteArray {
        require(invoiceIdPattern.matches(invoiceRef)) { "Invalid invoice reference" }
        val outFile = File("/tmp", "$invoiceRef.pdf")
        val proc = ProcessBuilder(
            "wkhtmltopdf",
            "https://internal.local/invoice/$invoiceRef",
            outFile.absolutePath
        ).start()
        proc.waitFor()
        return outFile.readBytes()
    }
}
