package com.acme.profile

import org.springframework.web.bind.annotation.GetMapping
import org.springframework.web.bind.annotation.RequestParam
import org.springframework.web.bind.annotation.RestController
import java.nio.file.Files
import java.nio.file.Paths

@RestController
class AvatarSafeController {
    private val avatarRoot = Paths.get("/var/data/avatars").toAbsolutePath().normalize()

    @GetMapping("/avatars")
    fun loadAvatar(@RequestParam file: String): ByteArray {
        val resolved = avatarRoot.resolve(file).normalize()
        if (!resolved.startsWith(avatarRoot)) {
            throw SecurityException("Path escapes avatar directory")
        }
        return Files.readAllBytes(resolved)
    }
}
