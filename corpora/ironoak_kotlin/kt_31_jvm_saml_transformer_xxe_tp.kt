package com.acme.saml

import java.io.StringReader
import java.io.StringWriter
import javax.xml.transform.TransformerFactory
import javax.xml.transform.stream.StreamResult
import javax.xml.transform.stream.StreamSource

class SamlTransformService {
    fun canonicalize(xmlText: String): String {
        val tf = TransformerFactory.newInstance()
        val writer = StringWriter()
        tf.newTransformer().transform(StreamSource(StringReader(xmlText)), StreamResult(writer))
        return writer.toString()
    }
}
