.text
.globl cmp_key_arm_safe
cmp_key_arm_safe:
    eor x2, x0, x1
    cmp x2, #0
    cset x0, eq
    ret
