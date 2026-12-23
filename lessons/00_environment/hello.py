import sys
import platform
from pathlib import Path

print("=== Security Toolkit ===")
print(f"Python Version: {platform.python_version()}")
print(f"Operating System: {platform.system()}")
print(f"Interpreter: {sys.executable}")
print(f"Working Directory: {Path.cwd()}")
