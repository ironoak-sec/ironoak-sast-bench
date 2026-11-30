package com.acme.auth

import com.auth0.jwt.JWT
import com.auth0.jwt.algorithms.Algorithm

class VerifiedTokenClaimsExtractor(signingSecret: String) {
    private val verifier = JWT.require(Algorithm.HMAC256(signingSecret))
        .withIssuer("acme-auth")
        .build()

    fun extractSubject(bearerToken: String): String {
        val verified = verifier.verify(bearerToken)
        return verified.subject
    }
}
