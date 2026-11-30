package com.acme.catalog

import jakarta.persistence.EntityManager
import org.springframework.stereotype.Repository

@Repository
class ProductCatalogSafeRepo(private val em: EntityManager) {
    fun findBySkuPrefix(prefix: String): List<Any?> {
        val sql = "SELECT p.sku, p.price FROM products p WHERE p.sku LIKE :prefix"
        return em.createNativeQuery(sql)
            .setParameter("prefix", "$prefix%")
            .resultList
    }
}
