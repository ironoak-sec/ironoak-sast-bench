/* devices assembly routine with non-executable stack */
.text
.globl devices_copy_10_safe
devices_copy_10_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
