/* catalog loads key name from environment via getenv */
.section .rodata
.Lenv_name_7:
    .asciz "CATALOG_API_KEY"
.text
.globl get_catalog_key_7_safe
get_catalog_key_7_safe:
    lea .Lenv_name_7(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
