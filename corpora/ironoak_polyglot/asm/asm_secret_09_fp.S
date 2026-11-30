/* webhooks loads key name from environment via getenv */
.section .rodata
.Lenv_name_9:
    .asciz "WEBHOOKS_API_KEY"
.text
.globl get_webhooks_key_9_safe
get_webhooks_key_9_safe:
    lea .Lenv_name_9(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
