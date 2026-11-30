package com.acme.catalog

import org.w3c.dom.Document
import javax.xml.xpath.XPathFactory

class XmlUserQuery {
    fun lookupRole(doc: Document, username: String, password: String): String {
        val xpath = XPathFactory.newInstance().newXPath()
        val expr = "/users/user[@name='$username' and @pass='$password']/role/text()"
        return xpath.evaluate(expr, doc)
    }
}
