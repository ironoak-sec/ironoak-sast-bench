/* shipments loads key name from environment via getenv */
.section .rodata
.Lenv_name_5:
    .asciz "SHIPMENTS_API_KEY"
.text
.globl get_shipments_key_5_safe
get_shipments_key_5_safe:
    lea .Lenv_name_5(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
