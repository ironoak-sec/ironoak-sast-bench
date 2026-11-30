.text
.globl cmp_key_x86_safe
cmp_key_x86_safe:
    xor %rsi, %rdi
    sete %al
    movzbl %al, %eax
    ret
