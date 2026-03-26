import subprocess
import shlex

def run_command(command, func, fun_args):
    process = subprocess.Popen(shlex.split(command), stdout=subprocess.PIPE)
    while True:
        output = process.stdout.readline()
        if output == '' and process.poll() is not None:
            break
        if output:
            func(str(output.strip().decode("utf-8")), fun_args)
    rc = process.poll()
    return rc


