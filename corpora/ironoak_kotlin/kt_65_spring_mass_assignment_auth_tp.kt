package com.acme.users

import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController

data class UserAccount(val id: Long, var email: String, var isAdmin: Boolean)

interface UserRepo { fun save(u: UserAccount): UserAccount }

@RestController
class ProfileUpdateController(private val repo: UserRepo) {
    @PostMapping("/profile/update")
    fun updateProfile(@RequestBody account: UserAccount): UserAccount {
        return repo.save(account)
    }
}
