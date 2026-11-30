package com.acme.profile

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import java.nio.file.Files
import java.nio.file.Paths

@RestController
class AvatarController {
    @GetMapping("/avatars")
    fun loadAvatar(@RequestParam file: String): ByteArray {
        val p = Paths.get("/var/data/avatars", file)
        return Files.readAllBytes(p)
    }
}
