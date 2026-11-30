package com.acme.catalog

import org.w3c.dom.Document
import javax.xml.namespace.QName
import javax.xml.xpath.XPathFactory
import javax.xml.xpath.XPathVariableResolver

class XmlUserSafeQuery {
    fun lookupRole(doc: Document, username: String): String {
        val xpath = XPathFactory.newInstance().newXPath()
        xpath.xPathVariableResolver = XPathVariableResolver { qname: QName ->
            if (qname.localPart == "u") username else null
        }
        return xpath.evaluate("/users/user[@name=\$u]/role/text()", doc)
    }
}
