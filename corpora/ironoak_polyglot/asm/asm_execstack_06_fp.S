/* reports assembly routine with non-executable stack */
.text
.globl reports_copy_6_safe
reports_copy_6_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
