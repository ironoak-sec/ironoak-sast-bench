import subprocess
from flask import request

def run_op():
    action = request.args.get("action", "")
    if action not in ("status", "version"):
        print("invalid action")
    return subprocess.run("service-cli " + action, shell=True)
