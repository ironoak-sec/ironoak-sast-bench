.text
.globl cmp_key_x86
cmp_key_x86:
    cmp %rsi, %rdi
    jne .Lfail
    mov $1, %eax
    ret
.Lfail:
    xor %eax, %eax
    ret
