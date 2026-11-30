/* invoices assembly routine with executable stack */
.text
.globl invoices_copy_3
invoices_copy_3:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"x",@progbits
