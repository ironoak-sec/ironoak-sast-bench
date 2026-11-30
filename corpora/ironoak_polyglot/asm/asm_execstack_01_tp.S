/* orders assembly routine with executable stack */
.text
.globl orders_copy_1
orders_copy_1:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"x",@progbits
