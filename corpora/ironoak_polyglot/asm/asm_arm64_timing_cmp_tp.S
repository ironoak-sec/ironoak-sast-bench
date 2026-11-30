.text
.globl cmp_key_arm
cmp_key_arm:
    cmp x0, x1
    b.ne .Lfail_arm
    mov x0, #1
    ret
.Lfail_arm:
    mov x0, #0
    ret
