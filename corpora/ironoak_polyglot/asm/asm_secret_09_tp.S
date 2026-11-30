/* webhooks embeds cleartext API password directly in .rodata */
.section .rodata
.globl webhooks_secret_9
webhooks_secret_9:
    .asciz "HardcodedAsmProdPassword_webhooks_09!"
.text
.globl get_webhooks_key_9
get_webhooks_key_9:
    lea webhooks_secret_9(%rip), %rax
    ret
.section .note.GNU-stack,"",@progbits
