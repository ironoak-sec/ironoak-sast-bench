package com.acme.rules

import javax.script.ScriptEngineManager

class RuleExpressionEvaluator {
    fun evaluateDiscount(userFormula: String): Any? {
        val engine = ScriptEngineManager().getEngineByName("nashorn")
        return engine.eval(userFormula)
    }
}
