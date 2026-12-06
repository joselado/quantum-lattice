# Installation

In this page we will now see how to install Quantum Lattice, how to launch
it, and how to keep it up to date.

## Requirements

Quantum Lattice is written in Python and runs on Linux, Mac and Windows. It
needs Python 3.11 or newer, because the version of jax it requires does not
support older ones. The required packages are PySide6, PySide6-Fluent-Widgets, numpy,
scipy, numba, matplotlib, multiprocess, dill, threadpoolctl and jax, and the
install script below takes care of them. pyqula itself is shipped inside the
application, so it does not have to be installed separately. On Windows,
install Python from [python.org](https://www.python.org/downloads/) and tick
"Add python.exe to PATH" in the installer.

## Installing

We first clone the repository and enter it,

```bash
git clone https://github.com/joselado/quantum-lattice
cd quantum-lattice
```

and then run the install script,

```bash
python install.py
```

Without git, we can download the repository as a ZIP file from GitHub,
extract it, and run the same command inside the extracted folder.

The script does three things. It checks that every required package can be
imported by this Python, and installs with pip only the ones that are missing.
It registers the `quantum-lattice` command. Finally it creates a launcher, a
desktop entry on Linux and a `.bat` file on Windows.

The application is installed for the Python that runs `install.py`. To install
it for another interpreter, for instance the one of a conda environment, we
give it explicitly,

```bash
python install.py --python /path/to/python
```

## Launching

After the installation, the application starts with

```bash
quantum-lattice
```

in a terminal. It always runs with the Python it was installed for, so there
is nothing else to configure. One window opens, with every mode as a page of
its sidebar, see [The window](interface.md).

On Linux the install script also writes a desktop entry, both in the folder
of the application and in the application menu of the user, so Quantum
Lattice can be launched with a click. On Windows
it writes `quantum-lattice.bat` in the folder of the application, and this
file can be pinned to the Start menu or to the taskbar. On a Mac we launch it
from the terminal.

## Updating

The bottom of the sidebar has an entry **Update Quantum Lattice**. It
downloads the latest version of the application, refreshes the required
packages and the launcher, and restarts the application. It works both for a
clone of the repository and for a plain download of its source. For a
clone that is already up to date, a message says so and the application
does not restart. A plain download has no history to compare with, so it is
always downloaded again and restarted. The packages and the launcher are
refreshed in every case.

An update restarts the window, so everything that was not saved is lost. Use
**Save results** first for any result you want to keep, see
[Saving your work](saving.md).

## Optional 3D views

A few buttons open an interactive 3D view, for instance **Show structure 3D**
and the 3D views of the magnetism. These use PyVista, a 3D plotting
package that is optional. The install script tries to install it, but the
installation does not fail if it cannot. Without PyVista these buttons do not
open anything, and everything else works as usual, since all the other plots
are drawn with matplotlib. To add PyVista later, run

```bash
pip install pyvista
```

with the same Python, or simply run `python install.py` again. The 3D views
also need a working OpenGL setup. When a 3D button opens nothing, see
[Troubleshooting](reference/troubleshooting.md).
