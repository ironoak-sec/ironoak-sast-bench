package com.acme.xml

import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController
import org.xml.sax.InputSource
import java.io.StringReader
import javax.xml.parsers.DocumentBuilderFactory

@RestController
class InvoiceXmlController {
    @PostMapping("/invoices/xml")
    fun parseInvoice(@RequestBody xmlBody: String): String {
        val dbf = DocumentBuilderFactory.newInstance()
        val doc = dbf.newDocumentBuilder().parse(InputSource(StringReader(xmlBody)))
        return doc.documentElement.textContent
    }
}
