package com.acme.saml

import java.io.StringReader
import java.io.StringWriter
import javax.xml.XMLConstants
import javax.xml.transform.TransformerFactory
import javax.xml.transform.stream.StreamResult
import javax.xml.transform.stream.StreamSource

class SamlTransformSafeService {
    fun canonicalize(xmlText: String): String {
        val tf = TransformerFactory.newInstance().apply {
            setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)
            setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "")
            setAttribute(XMLConstants.ACCESS_EXTERNAL_STYLESHEET, "")
        }
        val writer = StringWriter()
        tf.newTransformer().transform(StreamSource(StringReader(xmlText)), StreamResult(writer))
        return writer.toString()
    }
}
