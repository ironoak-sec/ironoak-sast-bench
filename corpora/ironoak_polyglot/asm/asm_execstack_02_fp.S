/* users assembly routine with non-executable stack */
.text
.globl users_copy_2_safe
users_copy_2_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
