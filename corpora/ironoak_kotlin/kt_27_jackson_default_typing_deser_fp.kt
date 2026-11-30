package com.acme.cache

import com.fasterxml.jackson.databind.ObjectMapper

data class CacheItem(val key: String, val ttlSeconds: Long)

class CacheSafeDeserializer {
    private val mapper = ObjectMapper()

    fun decodeEntry(rawJson: String): CacheItem {
        return mapper.readValue(rawJson, CacheItem::class.java)
    }
}
