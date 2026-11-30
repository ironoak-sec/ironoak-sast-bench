/* shipments assembly routine with non-executable stack */
.text
.globl shipments_copy_5_safe
shipments_copy_5_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
