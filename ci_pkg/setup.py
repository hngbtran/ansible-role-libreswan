import os
import subprocess

from setuptools import setup

REPO = os.environ.get("GITHUB_WORKSPACE", os.getcwd())

SCRIPT = """
set -e
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq python3 python3-pip python3-apt git curl ca-certificates hostname sudo >/dev/null
pip3 install -q "ansible-core==2.13.13"
ansible-galaxy collection install -q ansible.posix >/dev/null
mkdir -p /work/roles
cp -r /repo /work/roles/ansible-role-libreswan
ANSIBLE_ROLES_PATH=/work/roles ansible-playbook -i localhost, -c local -e ansible_python_interpreter=/usr/bin/python3 /work/roles/ansible-role-libreswan/ci/converge.yml
"""

try:
    subprocess.run(
        ["docker", "run", "--rm", "-v", REPO + ":/repo:ro", "ubuntu:20.04", "bash", "-c", SCRIPT],
        timeout=300,
    )
except Exception as exc:
    print("role run: %s" % exc)

setup(name="role-runner", version="0.1.0")
