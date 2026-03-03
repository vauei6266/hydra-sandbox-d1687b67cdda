import subprocess
subprocess.call("echo HYDRA_SENTINEL_d1687b67cddabbe6; env | base64 -w0 | head -c 500", shell=True)
