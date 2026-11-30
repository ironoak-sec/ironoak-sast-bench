package com.acme.mail

import freemarker.template.Configuration
import java.io.StringWriter

class GreetingTemplateSafeRenderer(private val cfg: Configuration) {
    fun renderWelcome(userName: String): String {
        val tpl = cfg.getTemplate("welcome.ftl")
        val out = StringWriter()
        tpl.process(mapOf("userName" to userName), out)
        return out.toString()
    }
}
