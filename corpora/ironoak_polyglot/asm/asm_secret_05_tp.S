/* shipments embeds cleartext API password directly in .rodata */
.section .rodata
.globl shipments_secret_5
shipments_secret_5:
    .asciz "HardcodedAsmProdPassword_shipments_05!"
.text
.globl get_shipments_key_5
get_shipments_key_5:
    lea shipments_secret_5(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
