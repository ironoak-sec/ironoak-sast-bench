/* devices calls unbounded strcpy into fixed stack buffer */
.text
.globl devices_load_10
devices_load_10:
    push %rbp
    mov %rsp, %rbp
    sub $64, %rsp
    mov %rdi, %rsi
    lea -64(%rbp), %rdi
    call strcpy
    leave
    ret
.section .note.GNU-stack,"",@progbits
