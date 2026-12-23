"""The interface toolkit shared by every mode.

Importing it puts pysrc/ first on sys.path, so that `import pyqula` is the
vendored pysrc/pyqula/ in every process of the application. Each entry point
(a <mode>.py, the shell, most ql-* scripts) only appends pysrc/, which is
enough to find this package but lets another pyqula win, one installed with
pip or an editable checkout. The window then ran on that copy while Ribbons'
SCF, which run_calculation.py computes in a child process, ran on the
vendored one."""
import os
import sys

_pysrc = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))
if sys.path[:1] != [_pysrc]: sys.path.insert(0, _pysrc)
