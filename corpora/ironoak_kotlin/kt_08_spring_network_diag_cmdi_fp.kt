package com.acme.ops

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class NetworkDiagSafeController {
    private val ipv4Regex = Regex("^((25[0-5]|2[0-4]\\d|[01]?\\d\\d?)\\.){3}(25[0-5]|2[0-4]\\d|[01]?\\d\\d?)$")

    @GetMapping("/ops/ping")
    fun pingHost(@RequestParam host: String): String {
        require(ipv4Regex.matches(host)) { "Invalid IPv4 target" }
        val process = ProcessBuilder("ping", "-c", "1", "--", host).start()
        return process.inputStream.bufferedReader().use { it.readText() }
    }
}
