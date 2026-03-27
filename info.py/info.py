import os
import socket
import datetime

print("=== SYSTEM INFO ===")
print("Time:", datetime.datetime.now())
print("Hostname:", socket.gethostname())
print("Current Files:", os.listdir())

# Safer than os.getlogin() inside Docker
print("User:", os.environ.get("USER"))
