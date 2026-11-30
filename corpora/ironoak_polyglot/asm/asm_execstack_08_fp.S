/* sessions assembly routine with non-executable stack */
.text
.globl sessions_copy_8_safe
sessions_copy_8_safe:
    mov %rdi, %rax
    ret
.section .note.GNU-stack,"",@progbits
