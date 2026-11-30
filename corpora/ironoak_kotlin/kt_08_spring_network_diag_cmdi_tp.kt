package com.acme.ops

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController

@RestController
class NetworkDiagController {
    @GetMapping("/ops/ping")
    fun pingHost(@RequestParam host: String): String {
        val cmd = arrayOf("/bin/sh", "-c", "ping -c 1 $host")
        val process = Runtime.getRuntime().exec(cmd)
        return process.inputStream.bufferedReader().use { it.readText() }
    }
}
