.text
.globl read_line_safe
read_line_safe:
    mov $64, %esi
    call fgets
    ret
