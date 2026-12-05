# Chapter 0 · Set up Python

## Install Python

- **macOS** — Download a stable Python 3 macOS installer from [Python.org](https://www.python.org/downloads/macos/). Open a new terminal and run `python3 --version`.
- **Windows** — Install the [Python install manager](https://docs.python.org/3/using/windows.html) from Python.org or the Microsoft Store. Open PowerShell, run `py install 3.14`, then check with `py -3.14 --version`.
- **Linux** — Run `python3 --version`. If Python is missing, install it with your distribution's package manager. On Ubuntu or Debian, run `sudo apt install python3 python3-venv`.

## Work with multiple Python versions

- **macOS** — Install each desired version using its own Python.org installer. If 3.13 and 3.14 are installed and on your PATH, use `python3.13 --version` and `python3.14 --version` to check them.
- **Linux** — If your distribution offers both versions, install the versioned packages and use commands such as `python3.13` and `python3.14`.
- **Windows** — With the install manager, run `py install 3.13 3.14` and `py list`. Select a version with `py -3.13` or `py -3.14`.

To isolate a project's packages, create a [virtual environment](https://docs.python.org/3/library/venv.html) using the version you want. From the repository root, use `python3.14 -m venv .venv` on macOS or Linux, or `py -3.14 -m venv .venv` on Windows. Substitute an installed version as needed. Check the environment with `.venv/bin/python --version` on macOS or Linux, or `.\.venv\Scripts\python.exe --version` in PowerShell.

## How to run

Open a terminal in the repository root, the folder containing this project's main README. Pass a script's path to Python.

| Environment | Command |
| --- | --- |
| macOS or Linux | `python3 chapter-01/hello.py` |
| Windows PowerShell | `py -3 chapter-01/hello.py` |
| macOS or Linux with a virtual environment | `.venv/bin/python chapter-01/hello.py` |
| Windows PowerShell with a virtual environment | `.\.venv\Scripts\python.exe chapter-01/hello.py` |

Run the interpreter command by itself to open the interactive prompt. Try `2 + 3`, then enter `exit()` to return to the shell.

[Continue to Chapter 1](../chapter-01/README.md)
