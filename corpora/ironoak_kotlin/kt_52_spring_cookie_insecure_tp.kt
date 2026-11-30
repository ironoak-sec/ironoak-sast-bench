package com.acme.auth

import jakarta.servlet.http.Cookie
import jakarta.servlet.http.HttpServletResponse
import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RestController

@RestController
class CookieIssuerController {
    @PostMapping("/login/cookie")
    fun setAuthCookie(resp: HttpServletResponse, sessionVal: String) {
        val cookie = Cookie("AUTH_SESSION", sessionVal)
        cookie.isHttpOnly = false
        cookie.secure = false
        resp.addCookie(cookie)
    }
}
