# Installation and troubleshooting

## Offline replay

Extract the complete ZIP and double-click Start Here.html in the extracted directory. Keep webapp beside this file. Choose Field guide for instructions and Experiment for the trace. If your browser restricts scripts in local files, use the live route below or open the book PDF. The offline viewer reads saved results. The live route recomputes them.

## A first installation

For a single command use `python start.py` with Python 3.12, or `python3.12 start.py` on a Unix system. It prepares .venv on first use and starts the browser. Use `python start.py --check` to prepare it without opening any windows. This is also the preferred route when PowerShell does not permit scripts.

Use a recent 64-bit CPython 3.12 with pip and venv. A browser is the only other requirement for the workbench. The book files need no Python installation. Keep the extracted folder in a writable local directory. A virtual environment belongs to one interpreter and path. Recreate it after moving the folder.

In a terminal beside lab.py, run `python --version`. Confirm that the displayed version begins with 3.12. On Windows a Store message means the command is a shortcut. Use an installed interpreter, for example `py -3.12` when the Python launcher is available. An absolute interpreter path can be passed to bootstrap.ps1 using -Python.

On Windows the bootstrap script creates .venv and uses its own interpreter for installation. No activation or policy change is required. If scripts are restricted use the following individual commands.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe lab.py doctor
.\.venv\Scripts\python.exe lab.py test --lab 01
.\.venv\Scripts\python.exe lab.py serve --open
```

The first line creates the environment. The second requests binary distributions for the core modules. The third prints versions and readiness. The fourth checks the first exercise before the server starts. The last command opens a loopback address in your default browser. In the rest of the course replace python with this environment's interpreter. Keep the terminal open.

On a Unix shell, run `sh bootstrap.sh`. Choose a particular Python with `PYTHON=python3.12 sh bootstrap.sh`. Use `.venv/bin/python` in subsequent commands. In WSL2 keep the environment on the Linux filesystem and run the Linux commands. If automatic browser opening fails, use the printed loopback address in a browser on the same computer. The server does not listen on public interfaces.

## Offline classroom

On a connected computer of the same operating system, Python version and architecture, run `python -m pip download --only-binary=:all: -r requirements.txt -d wheels`. This saves compatible wheels and dependencies. Transfer the course and wheels directory to the offline computer. After creating its virtual environment run `python -m pip install --no-index --find-links wheels -r requirements.txt` with that environment's interpreter. The two installer switches disable package-index access and select the local files. Substitute requirements.lock for the full authoring environment. No runtime network service is necessary.

## Optional studio

Use `.\bootstrap.ps1 -Full` or `sh bootstrap.sh --full` for the pinned compiler, book builder, cocotb and review tools. These add a substantial compiler package. The core labs use the included compiled fixtures without this step.

For Windows x64 only, `.\scripts\portable.ps1 -Destination .\tools -Hardware` downloads the selected QEMU, Renode and OSS CAD Suite releases over HTTPS, checks the SHA-256 digest for each archive before extraction and unpacks them under tools. Omit -Hardware for only the emulators. The archives together are about 726 MB. Allow several gigabytes for unpacking and compiler caches. Use a destination without spaces for best tool compatibility. No administrator rights or changes to the global path are required. The scripts also accept a separate tool folder via the VHL_TOOLS environment variable. On other platforms install native equivalents and put their commands on the path. Simulators and development headers are not shipped in the course archive.

## When something goes wrong

- An import error usually means installation and execution used different interpreters. Check `python -c "import sys; print(sys.executable)"` and `python -m pip check`. The first prints the interpreter path. The second checks dependency consistency.
- A missing binary wheel usually means an unsupported version or architecture. Use 64-bit Python 3.12 and check the package index instead of compiling an unknown dependency.
- A busy or reserved port can cause Windows error 10013. Use `python lab.py serve --port 0 --open` to let the operating system select an available port. Progress is stored by browser origin, so use the same fixed port for later sessions if possible.
- A blank waveform may mean the browser cannot reach the loopback service. Reload after starting the server and verify the printed URL. Use the raw observations or command line for a text alternative.
- A missing emulator does not prevent reading the captured table or running the models. Confirm the optional tool path and use the matching release before debugging the board.
- An interrupted download or hash mismatch is a failed installation. Preserve the diagnostic and retry in a new empty tools directory. Never bypass a verification failure.
- When time or memory is limited, run the basic path first. Build the firmware and run RTL tests separately. No GPU is used.
