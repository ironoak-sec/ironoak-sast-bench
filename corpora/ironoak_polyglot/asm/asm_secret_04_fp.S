/* tickets loads key name from environment via getenv */
.section .rodata
.Lenv_name_4:
    .asciz "TICKETS_API_KEY"
.text
.globl get_tickets_key_4_safe
get_tickets_key_4_safe:
    lea .Lenv_name_4(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
