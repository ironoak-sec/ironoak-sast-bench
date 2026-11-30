/* sessions assembly routine with executable stack */
.text
.globl sessions_copy_8
sessions_copy_8:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"x",@progbits
