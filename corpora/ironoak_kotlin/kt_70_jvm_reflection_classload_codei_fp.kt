package com.acme.plugins

class SafeHandlerRegistry(private val handlers: Map<String, () -> Any>) {
    fun instantiate(handlerKey: String): Any {
        val factory = handlers[handlerKey] ?: throw IllegalArgumentException("Unknown handler")
        return factory()
    }
}
