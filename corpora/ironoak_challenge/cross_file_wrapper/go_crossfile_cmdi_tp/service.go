package app

func RunHostCheck(target string) ([]byte, error) {
	return ExecShell("ping -c 1 " + target)
}
