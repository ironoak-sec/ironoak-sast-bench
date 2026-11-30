package com.acme.session

import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController
import java.io.ByteArrayInputStream
import java.io.ObjectInputStream
import java.util.Base64

@RestController
class SessionRestoreController {
    @PostMapping("/session/restore")
    fun restore(@RequestBody encoded: String): String {
        val raw = Base64.getDecoder().decode(encoded)
        ObjectInputStream(ByteArrayInputStream(raw)).use { ois ->
            val obj = ois.readObject()
            return obj.toString()
        }
    }
}
