/* orders loads key name from environment via getenv */
.section .rodata
.Lenv_name_1:
    .asciz "ORDERS_API_KEY"
.text
.globl get_orders_key_1_safe
get_orders_key_1_safe:
    lea .Lenv_name_1(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
