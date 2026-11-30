/* devices loads key name from environment via getenv */
.section .rodata
.Lenv_name_10:
    .asciz "DEVICES_API_KEY"
.text
.globl get_devices_key_10_safe
get_devices_key_10_safe:
    lea .Lenv_name_10(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
