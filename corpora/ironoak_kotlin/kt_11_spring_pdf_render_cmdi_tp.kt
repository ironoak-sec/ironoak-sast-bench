package com.acme.reports

import org.springframework.stereotype.Service

@Service
class PdfRenderService {
    fun renderInvoice(invoiceRef: String): ByteArray {
        val shellCmd = "wkhtmltopdf https://internal.local/invoice/$invoiceRef /tmp/$invoiceRef.pdf"
        val proc = Runtime.getRuntime().exec(arrayOf("/bin/sh", "-c", shellCmd))
        proc.waitFor()
        return java.io.File("/tmp/$invoiceRef.pdf").readBytes()
    }
}
