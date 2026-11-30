/* orders embeds cleartext API password directly in .rodata */
.section .rodata
.globl orders_secret_1
orders_secret_1:
    .asciz "HardcodedAsmProdPassword_orders_01!"
.text
.globl get_orders_key_1
get_orders_key_1:
    lea orders_secret_1(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
