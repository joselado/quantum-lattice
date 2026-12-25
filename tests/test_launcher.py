"""The launcher that install.py writes, on the systems the suite does not run on."""
import os
import shlex

import pytest

from interpreter import pycommand


@pytest.mark.parametrize("installed", [None, r"C:\My Programs\quantum-lattice.exe"])
def test_windows_launcher_quotes_each_part(tmp_path, monkeypatch, installed):
    # without the console script, the interpreter and the script were inside
    # one pair of quotes, which Windows reads as the name of one program
    monkeypatch.setattr(pycommand.platform, "system", lambda: "Windows")
    monkeypatch.setattr(pycommand.shutil, "which", lambda name: installed)
    monkeypatch.setattr(pycommand, "get_qh_path", lambda: str(tmp_path))
    monkeypatch.setattr(pycommand, "get_python", lambda: r"C:\My Python\python.exe")
    pycommand.create_icon()
    lines = (tmp_path / "quantum-lattice.bat").read_text().split("\n")
    script = os.path.join(str(tmp_path), "bin", "quantum-lattice")
    expected = [installed] if installed else [r"C:\My Python\python.exe", script]
    assert lines[0] == "@echo off"
    assert shlex.split(lines[1].replace("\\", "\\\\")) == expected
    assert pycommand.get_qh_command() == expected
