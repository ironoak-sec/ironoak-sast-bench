/* users embeds cleartext API password directly in .rodata */
.section .rodata
.globl users_secret_2
users_secret_2:
    .asciz "HardcodedAsmProdPassword_users_02!"
.text
.globl get_users_key_2
get_users_key_2:
    lea users_secret_2(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
