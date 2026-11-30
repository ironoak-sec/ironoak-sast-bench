/* reports assembly routine with executable stack */
.text
.globl reports_copy_6
reports_copy_6:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"x",@progbits
