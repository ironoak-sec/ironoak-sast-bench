/* invoices loads key name from environment via getenv */
.section .rodata
.Lenv_name_3:
    .asciz "INVOICES_API_KEY"
.text
.globl get_invoices_key_3_safe
get_invoices_key_3_safe:
    lea .Lenv_name_3(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
