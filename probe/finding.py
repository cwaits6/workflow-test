# Deliberate Semgrep finding to exercise the shared workflow. Not shipped code.
import subprocess


def run(user_input):
    return subprocess.call(user_input, shell=True)
