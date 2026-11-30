package com.acme.auth

import jakarta.servlet.http.Cookie
import jakarta.servlet.http.HttpServletResponse
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RestController

@RestController
class CookieIssuerSafeController {
    @PostMapping("/login/cookie")
    fun setAuthCookie(resp: HttpServletResponse, sessionVal: String) {
        val cookie = Cookie("AUTH_SESSION", sessionVal).apply {
            isHttpOnly = true
            secure = true
            path = "/"
        }
        resp.addCookie(cookie)
    }
}
