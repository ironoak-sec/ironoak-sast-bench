/* catalog assembly routine with non-executable stack */
.text
.globl catalog_copy_7_safe
catalog_copy_7_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
