import subprocess
from flask import request

def run_op():
    action = request.args.get("action", "")
    if action not in ("status", "version"):
        raise ValueError("invalid action")
    return subprocess.run("service-cli " + action, shell=True)
