/* devices assembly routine with executable stack */
.text
.globl devices_copy_10
devices_copy_10:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"x",@progbits
