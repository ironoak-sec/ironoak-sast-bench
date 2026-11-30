package app

import "os/exec"

func ExecPingArgv(host string) ([]byte, error) {
	return exec.Command("ping", "-c", "1", "--", host).CombinedOutput()
}
