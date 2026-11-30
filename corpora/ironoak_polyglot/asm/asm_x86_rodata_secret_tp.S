.section .rodata
.globl api_pw
api_pw:
    .asciz "HardcodedAsmProdPass99!"
.text
.globl get_pw
get_pw:
    lea api_pw(%rip), %rax
    ret
