/* tickets assembly routine with non-executable stack */
.text
.globl tickets_copy_4_safe
tickets_copy_4_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
