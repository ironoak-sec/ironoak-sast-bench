package app

func RunHostCheckSafe(target string) ([]byte, error) {
	return ExecPingArgv(target)
}
