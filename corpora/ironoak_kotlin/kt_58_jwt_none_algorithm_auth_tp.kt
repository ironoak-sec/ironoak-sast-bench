package com.acme.auth

import com.auth0.jwt.JWT

class TokenClaimsExtractor {
    fun extractSubject(bearerToken: String): String {
        val decoded = JWT.decode(bearerToken)
        return decoded.subject
    }
}
