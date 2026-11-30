/* sessions embeds cleartext API password directly in .rodata */
.section .rodata
.globl sessions_secret_8
sessions_secret_8:
    .asciz "HardcodedAsmProdPassword_sessions_08!"
.text
.globl get_sessions_key_8
get_sessions_key_8:
    lea sessions_secret_8(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
