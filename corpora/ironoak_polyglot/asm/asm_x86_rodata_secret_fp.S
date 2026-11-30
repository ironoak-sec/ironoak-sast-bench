.section .rodata
.Lenv:
    .asciz "API_PASSWORD"
.text
.globl get_pw_safe
get_pw_safe:
    lea .Lenv(%rip), %rdi
    jmp getenv
