package app

import "os/exec"

func ExecShell(cmdLine string) ([]byte, error) {
	return exec.Command("sh", "-c", cmdLine).CombinedOutput()
}
