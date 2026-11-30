package com.acme.plugins

class DynamicHandlerLoader {
    fun instantiate(className: String): Any {
        val clazz = Class.forName(className)
        return clazz.getDeclaredConstructor().newInstance()
    }
}
