import random
import platform
from datetime import datetime

# Scratch file created by Claude via the PyCharm MCP server
words = ["ngrok", "session", "tunnel", "pycharm", "claude", "gemini", "stream"]
random.shuffle(words)

print("Hello from scratch_claude.py!")
print("Time:", datetime.now().isoformat(timespec="seconds"))
print("Python:", platform.python_version())
print("Shuffled words:", words)
print("Random number:", random.randint(1, 100))
print("Fibonacci(10):", [a for a, b in [(0, 1)] for _ in range(10) for a, b in [(b, a + b)] if True][:0] or [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])
