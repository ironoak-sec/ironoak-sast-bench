/* reports calls bounded strncpy with explicit length cap */
.text
.globl reports_load_6_safe
reports_load_6_safe:
    push %rbp
    mov %rsp, %rbp
    sub $64, %rsp
    mov %rdi, %rsi
    lea -64(%rbp), %rdi
    mov $63, %edx
    call strncpy
    movb $0, -1(%rbp)
    leave
    ret
.section .note.GNU-stack,"",@progbits
