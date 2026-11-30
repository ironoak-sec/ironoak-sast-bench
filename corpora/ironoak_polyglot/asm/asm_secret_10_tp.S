/* devices embeds cleartext API password directly in .rodata */
.section .rodata
.globl devices_secret_10
devices_secret_10:
    .asciz "HardcodedAsmProdPassword_devices_10!"
.text
.globl get_devices_key_10
get_devices_key_10:
    lea devices_secret_10(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
