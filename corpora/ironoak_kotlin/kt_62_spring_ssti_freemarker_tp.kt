package com.acme.mail

import freemarker.template.Configuration
import freemarker.template.Template
import java.io.StringReader
import java.io.StringWriter

class GreetingTemplateRenderer(private val cfg: Configuration) {
    fun renderCustom(userTemplate: String, model: Map<String, Any>): String {
        val tpl = Template("inline", StringReader(userTemplate), cfg)
        val out = StringWriter()
        tpl.process(model, out)
        return out.toString()
    }
}
