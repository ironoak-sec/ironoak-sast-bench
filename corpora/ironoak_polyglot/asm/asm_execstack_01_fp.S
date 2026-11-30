/* orders assembly routine with non-executable stack */
.text
.globl orders_copy_1_safe
orders_copy_1_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
