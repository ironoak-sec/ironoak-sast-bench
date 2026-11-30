/* tickets embeds cleartext API password directly in .rodata */
.section .rodata
.globl tickets_secret_4
tickets_secret_4:
    .asciz "HardcodedAsmProdPassword_tickets_04!"
.text
.globl get_tickets_key_4
get_tickets_key_4:
    lea tickets_secret_4(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
