/* webhooks assembly routine with non-executable stack */
.text
.globl webhooks_copy_9_safe
webhooks_copy_9_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
