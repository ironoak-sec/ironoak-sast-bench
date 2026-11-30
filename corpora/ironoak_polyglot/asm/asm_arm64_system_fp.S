.text
.globl run_cmd_arm_safe
run_cmd_arm_safe:
    bl execve
    ret
