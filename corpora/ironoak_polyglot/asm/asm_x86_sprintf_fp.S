.text
.globl fmt_buf_safe
fmt_buf_safe:
    call snprintf
    ret
