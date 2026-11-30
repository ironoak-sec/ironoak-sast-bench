/* orders calls unbounded strcpy into fixed stack buffer */
.text
.globl orders_load_1
orders_load_1:
    push %rbp
    mov %rsp, %rbp
    sub $64, %rsp
    mov %rdi, %rsi
    lea -64(%rbp), %rdi
    call strcpy
    leave
    ret
.section .note.GNU-stack,"",@progbits
