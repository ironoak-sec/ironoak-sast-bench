/* reports embeds cleartext API password directly in .rodata */
.section .rodata
.globl reports_secret_6
reports_secret_6:
    .asciz "HardcodedAsmProdPassword_reports_06!"
.text
.globl get_reports_key_6
get_reports_key_6:
    lea reports_secret_6(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
