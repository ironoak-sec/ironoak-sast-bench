package com.acme.crm

import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class CustomerLookupController(private val jdbc: JdbcTemplate) {
    @GetMapping("/api/customers")
    fun findByEmail(@RequestParam email: String): List<Map<String, Any>> {
        val query = "SELECT id, full_name, tier FROM customers WHERE email = '" + email + "'"
        return jdbc.queryForList(query)
    }
}
