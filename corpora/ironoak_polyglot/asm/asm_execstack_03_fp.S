/* invoices assembly routine with non-executable stack */
.text
.globl invoices_copy_3_safe
invoices_copy_3_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
