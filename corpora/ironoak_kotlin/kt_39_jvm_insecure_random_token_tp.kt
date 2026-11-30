package com.acme.recovery

import java.util.Random

class ResetTokenGenerator {
    private val rng = Random()

    fun nextResetCode(): String {
        val partA = rng.nextLong().toString(16)
        val partB = rng.nextLong().toString(16)
        return "$partA-$partB"
    }
}
