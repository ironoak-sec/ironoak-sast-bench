package com.acme.users

import org.springframework.web.bind.annotation.PostMapping
import org.springframework.web.bind.annotation.RequestBody
import org.springframework.web.bind.annotation.RestController

data class ProfilePatchDto(val email: String)
data class ManagedAccount(val id: Long, var email: String, val isAdmin: Boolean)

interface ManagedUserRepo {
    fun findById(id: Long): ManagedAccount
    fun save(u: ManagedAccount): ManagedAccount
}

@RestController
class ProfileUpdateSafeController(private val repo: ManagedUserRepo) {
    @PostMapping("/profile/update")
    fun updateProfile(currentUserId: Long, @RequestBody patch: ProfilePatchDto): ManagedAccount {
        val existing = repo.findById(currentUserId)
        existing.email = patch.email
        return repo.save(existing)
    }
}
