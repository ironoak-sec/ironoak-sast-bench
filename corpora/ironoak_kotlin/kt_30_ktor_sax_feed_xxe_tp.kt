package com.acme.feeds

import org.xml.sax.InputSource
import org.xml.sax.helpers.DefaultHandler
import java.io.StringReader
import javax.xml.parsers.SAXParserFactory

class FeedParserService {
    fun ingestRss(rssPayload: String) {
        val spf = SAXParserFactory.newInstance()
        val parser = spf.newSAXParser()
        parser.parse(InputSource(StringReader(rssPayload)), DefaultHandler())
    }
}
