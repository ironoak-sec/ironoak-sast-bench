/* catalog assembly routine with executable stack */
.text
.globl catalog_copy_7
catalog_copy_7:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"x",@progbits
