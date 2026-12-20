# (c) 2026 Vlad-Andrei Pomirleanu
"""Local process boundary. No remote imports or network connections."""

import sys
import os

sys.dont_write_bytecode = True
os.environ.update(MPLBACKEND="Agg", OMP_NUM_THREADS="2", OPENBLAS_NUM_THREADS="1")
BLOCKED = {"modal", "boto3", "botocore", "google.cloud", "azure", "ray", "paramiko", "fabric"}
ATTEMPTS = []
ACTIVE = True
DENIED_EVENTS = {
    "socket.connect",
    "socket.sendto",
    "socket.getaddrinfo",
    "socket.gethostbyname",
    "socket.bind",
    "socket.gethostbyaddr",
    "socket.getnameinfo",
    "socket.sendmsg",
}


def audit(event, args):
    if (
        event == "import"
        and isinstance(args[0], str)
        and (args[0].split(".")[0] in BLOCKED or args[0].startswith("google.cloud"))
    ):
        ATTEMPTS.append("import")
        raise PermissionError("External runtime disabled")
    if event in DENIED_EVENTS or (
        event == "socket.__new__" and len(args) > 1 and args[1] in (2, 30)
    ):
        ATTEMPTS.append(event)
        raise PermissionError("Local experiment only")


sys.addaudithook(audit)
