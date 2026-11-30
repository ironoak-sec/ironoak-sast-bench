.text
.globl copy_x86_safe
copy_x86_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
