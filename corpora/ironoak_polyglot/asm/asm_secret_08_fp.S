/* sessions loads key name from environment via getenv */
.section .rodata
.Lenv_name_8:
    .asciz "SESSIONS_API_KEY"
.text
.globl get_sessions_key_8_safe
get_sessions_key_8_safe:
    lea .Lenv_name_8(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
