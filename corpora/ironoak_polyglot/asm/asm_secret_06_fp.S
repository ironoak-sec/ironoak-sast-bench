/* reports loads key name from environment via getenv */
.section .rodata
.Lenv_name_6:
    .asciz "REPORTS_API_KEY"
.text
.globl get_reports_key_6_safe
get_reports_key_6_safe:
    lea .Lenv_name_6(%rip), %rdi
    jmp getenv
.section .note.GNU-stack,"",@progbits
