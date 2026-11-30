package com.acme.feeds

import org.xml.sax.InputSource
import org.xml.sax.helpers.DefaultHandler
import java.io.StringReader
import javax.xml.XMLConstants
import javax.xml.parsers.SAXParserFactory

class FeedParserSafeService {
    fun ingestRss(rssPayload: String) {
        val spf = SAXParserFactory.newInstance().apply {
            setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true)
            setFeature("http://apache.org/xml/features/disallow-doctype-decl", true)
            setFeature("http://xml.org/sax/features/external-general-entities", false)
            setFeature("http://xml.org/sax/features/external-parameter-entities", false)
        }
        val parser = spf.newSAXParser()
        parser.parse(InputSource(StringReader(rssPayload)), DefaultHandler())
    }
}
