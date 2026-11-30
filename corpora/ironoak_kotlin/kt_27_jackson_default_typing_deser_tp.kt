package com.acme.cache

import com.fasterxml.jackson.databind.ObjectMapper

class CacheDeserializer {
    private val mapper = ObjectMapper().apply {
        enableDefaultTyping()
    }

    fun decodeEntry(rawJson: String): Any {
        return mapper.readValue(rawJson, Any::class.java)
    }
}
