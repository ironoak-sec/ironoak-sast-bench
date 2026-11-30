/* users loads key name from environment via getenv */
.section .rodata
.Lenv_name_2:
    .asciz "USERS_API_KEY"
.text
.globl get_users_key_2_safe
get_users_key_2_safe:
    lea .Lenv_name_2(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
