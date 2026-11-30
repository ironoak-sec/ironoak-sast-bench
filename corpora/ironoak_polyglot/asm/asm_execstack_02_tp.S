/* users assembly routine with executable stack */
.text
.globl users_copy_2
users_copy_2:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"x",@progbits
