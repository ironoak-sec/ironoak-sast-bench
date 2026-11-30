/* invoices embeds cleartext API password directly in .rodata */
.section .rodata
.globl invoices_secret_3
invoices_secret_3:
    .asciz "HardcodedAsmProdPassword_invoices_03!"
.text
.globl get_invoices_key_3
get_invoices_key_3:
    lea invoices_secret_3(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
