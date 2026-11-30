package com.acme.rules

class RuleExpressionSafeEvaluator {
    fun evaluateDiscount(tier: String, subtotal: Double): Double = when (tier) {
        "GOLD" -> subtotal * 0.85
        "SILVER" -> subtotal * 0.92
        else -> subtotal
    }
}
