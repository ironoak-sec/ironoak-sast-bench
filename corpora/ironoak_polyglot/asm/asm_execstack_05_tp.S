/* shipments assembly routine with executable stack */
.text
.globl shipments_copy_5
shipments_copy_5:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"x",@progbits
