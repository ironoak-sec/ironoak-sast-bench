/* catalog embeds cleartext API password directly in .rodata */
.section .rodata
.globl catalog_secret_7
catalog_secret_7:
    .asciz "HardcodedAsmProdPassword_catalog_07!"
.text
.globl get_catalog_key_7
get_catalog_key_7:
    lea catalog_secret_7(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
