/* tickets assembly routine with executable stack */
.text
.globl tickets_copy_4
tickets_copy_4:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"x",@progbits
