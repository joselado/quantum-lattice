"""The cache of the mean-field solution, and what runs on top of it.

- A solution is reused only for the state of the page it was solved for,
  whatever changed the page: typing, a sweep, an edit during the solve, the
  atom picker.
- The sweep of 2d and multilayergraphene solves the mean field at each
  value.
- Show IETS QDOS after a solve uses the k-mesh of the loop, which pyqula
  requires; Show Fermi surface works with the default fields.
- The serial/parallel switch acts in both directions.
"""
import contextlib
import io
import os
import subprocess
import sys

import numpy as np
import pytest

from _handler_harness import import_mode, set_combo, set_field, activate, run_button
from interfacetk import common, qtwrap


def _quiet(fn, *args):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*args)


@pytest.fixture
def page(monkeypatch):
    """The Sheets page with the plotting scripts and the solve stubbed: a
    solve saves the bare Hamiltonian and counts itself."""
    monkeypatch.setattr(common, "execute_script", lambda *a, **k: None)
    m = import_mode("2d")
    activate(m)
    m.solves = []

    def solve():
        m.solves.append(qtwrap.get("mAB"))
        m.initialize().save()
        if m.during_solve: m.during_solve()
    m.during_solve = None
    m.pickup = lambda: _quiet(lambda: common.pickup_hamiltonian(
        qtwrap, m.initialize, do_scf=True, solve=solve))
    m.window.do_scf.setChecked(True)
    return m


def test_solution_is_reused_until_the_page_changes(page):
    page.pickup()
    page.pickup()
    assert len(page.solves) == 1
    page.window.do_scf.setChecked(False)
    page.window.do_scf.setChecked(True)  # the switch itself is no change
    set_field(page, "bands_nk" if hasattr(page.window, "bands_nk") else "dos_nk", "33")
    page.pickup()
    assert len(page.solves) == 1
    qtwrap.modify("mAB", 0.3)  # written by a handler, not typed
    page.pickup()
    assert len(page.solves) == 2
    set_combo(page, "lattice", "Square")
    page.pickup()
    assert len(page.solves) == 3


def test_edit_during_the_solve_is_not_lost(page):
    page.during_solve = lambda: qtwrap.modify("mAB", 0.7)
    page.pickup()
    page.during_solve = None
    page.pickup()
    assert page.solves == [0.0, 0.7]


def test_atom_selection_written_later_counts(page):
    page.window.remove_selected.setChecked(True)
    page.window.remove_single_bonded.setChecked(False)
    page.pickup()  # nothing picked yet
    with open("REMOVE_ATOMS.INFO", "w") as f: f.write("0\n")
    page.pickup()
    assert len(page.solves) == 2


def test_removing_every_atom_says_so(page):
    page.window.remove_selected.setChecked(True)
    with open("REMOVE_ATOMS.INFO", "w") as f: f.write("0\n1\n")
    with pytest.raises(ValueError, match="No atoms are left"):
        _quiet(page.initialize)


def test_failed_solve_leaves_no_valid_solution(page):
    page.pickup()
    qtwrap.modify("mAB", 0.2)
    def fail(): raise RuntimeError("no convergence")
    page.during_solve = fail
    with pytest.raises(RuntimeError): page.pickup()
    qtwrap.modify("mAB", 0.0)  # back to the state of the first solution
    page.during_solve = None
    page.pickup()
    assert len(page.solves) == 3


@pytest.mark.parametrize("mode", ["2d", "multilayergraphene"])
def test_sweep_solves_the_mean_field_at_each_value(mode, monkeypatch):
    monkeypatch.setattr(common, "execute_script", lambda *a, **k: None)
    m = import_mode(mode)
    activate(m)
    set_field(m, "nk_scf" if hasattr(m.window, "nk_scf") else "scf_nk", "2")
    set_field(m, "U", "1.0")
    m.window.do_scf.setChecked(True)
    set_combo(m, "sweep_parameter", "Sublattice imbalance")
    set_combo(m, "sweep_task", "Indirect gap")
    for name, value in [("sweep_initial", 0.5), ("sweep_final", 1.5), ("sweep_steps", 2)]:
        set_field(m, name, value)
    _quiet(run_button, m, "compute_sweep")
    gaps = np.genfromtxt("SWEEP.OUT")[:, 1]
    assert gaps[1] > gaps[0] + 0.5


def test_exchange_component_of_the_sweep():
    m = import_mode("multilayergraphene")
    activate(m)
    set_field(m, "exchange", "0.2")  # one number only
    common.set_sweep_value(qtwrap, "Jz", 0.3)
    assert np.allclose(qtwrap.get_array("exchange"), [0.2, 0., 0.3])


def test_iets_uses_the_mesh_of_the_loop(monkeypatch):
    monkeypatch.setattr(common, "execute_script", lambda *a, **k: None)
    m = import_mode("1d")
    activate(m)
    set_field(m, "nk_iets", "80")
    asked = []

    class H:
        has_spin, dimensionality, nk, intra = True, 1, 10, np.zeros((80, 80))
        def get_qdos_iets(self, energies=None, nq=None, nk=None, delta=None):
            asked.append(nk)
            return None, energies, np.zeros((nq, len(energies)))
    warned = []
    monkeypatch.setattr(common, "warn", lambda w, title, text: warned.append(text))
    h = H()
    set_field(m, "nq_iets", "2")
    common.get_iets_qdos(h, qtwrap)
    assert not warned
    h.nk = None
    set_field(m, "nq_iets", "80")
    common.get_iets_qdos(h, qtwrap)
    assert asked == [None, 80]
    assert len(warned) == 1 and "hours" in warned[0]


@pytest.mark.parametrize("mode", ["2d", "2dslab", "multilayergraphene", "heavyfermion"])
def test_fermi_surface_with_default_fields(mode, monkeypatch):
    commands = []
    monkeypatch.setattr(common, "execute_script", lambda c, *a, **k: commands.append(c))
    m = import_mode(mode)
    set_field(m, "fs_nk", "4")
    _quiet(run_button, m, "show_fermi_surface")
    assert commands


def test_parallel_switch_acts_on_every_click_in_both_directions(monkeypatch):
    """With the real pool of pyqula: a click starts it, a second one keeps
    it, and a click after the switch is turned off closes it."""
    from pyqula import parallel
    from pyqula.paralleltk import multiprocess as backend
    monkeypatch.setattr(os, "cpu_count", lambda: 2)
    m = import_mode("0d")
    seen = []
    click = m.window._with_own_scratch_dir(
        lambda: seen.append((parallel.cores, backend._pool)))
    try:
        for on in (False, True, True, False):
            qtwrap.set_parallel_execution(on)
            click()
    finally:
        qtwrap.set_parallel_execution(False)
        click()
    cores, pools = zip(*seen)
    assert cores == (1, 2, 2, 1, 1)
    assert pools[1] is not None and pools[1] is pools[2]  # kept
    assert pools[0] is None and pools[3] is None


@pytest.mark.parametrize("script", ["interface-pyqt/1d/1d.py",
                                    "bin/versions/quantum-lattice-pyqt"])
def test_vendored_pyqula_wins_over_another_one(script, tmp_path):
    """Another pyqula earlier on the path of the interpreter, as pip puts an
    installed or an editable one, is not the one a page imports."""
    from _handler_harness import QLROOT
    other = tmp_path / "pyqula"
    other.mkdir()
    (other / "__init__.py").write_text("raise ImportError('the other pyqula')")
    code = ("import runpy, sys; sys.argv = [%r];"
            "sys.path.insert(0, %r);"  # as when the script is launched itself
            "runpy.run_path(sys.argv[0], run_name='page');"
            "from interfacetk import qlinterface; import pyqula; print(pyqula.__file__)")
    path = os.path.join(QLROOT, script)
    env = dict(os.environ, PYTHONPATH=str(tmp_path), QT_QPA_PLATFORM="offscreen")
    out = subprocess.run([sys.executable, "-c", code % (path, os.path.dirname(path))], env=env,
                         capture_output=True, text=True, timeout=120)
    assert out.returncode == 0, out.stderr[-600:]
    found = os.path.realpath(out.stdout.strip().splitlines()[-1])
    assert found.startswith(os.path.join(QLROOT, "pysrc")), found


def test_every_plotting_script_compiles_without_warnings():
    import warnings
    from _handler_harness import QLROOT
    folder = os.path.join(QLROOT, "utilities")
    for name in sorted(os.listdir(folder)):
        path = os.path.join(folder, name)
        if not os.path.isfile(path): continue
        with open(path) as f: source = f.read()
        if not name.endswith(".py") and "python" not in source[:60]: continue
        with warnings.catch_warnings():
            warnings.simplefilter("error")
            compile(source, path, "exec")


def test_huge_island_is_rebuilt_only_for_its_own_fields(monkeypatch):
    """The atoms picked on an island survive a change of a smearing, and go
    when the island changes."""
    m = import_mode("huge_0d")
    activate(m)
    builds = []
    monkeypatch.setattr(m.handlers, "initialize", lambda q: builds.append(1))
    m._ensure_initialized()
    set_field(m, "smearing_local_dos", "0.07")
    m._ensure_initialized()
    assert len(builds) == 1
    set_field(m, "island_size", "5")
    m._ensure_initialized()
    assert len(builds) == 2


@pytest.mark.parametrize("mode", ["latticegas", "latticeising"])
def test_edit_during_an_anneal_is_not_lost(mode, monkeypatch):
    m = import_mode(mode)
    activate(m)
    set_field(m, "ntries", "50")
    set_field(m, "n_snapshots", "3")
    _quiet(m.run_anneal)
    assert not m._needs_live_anneal()
    write = m._write_configuration_frames
    monkeypatch.setattr(m, "_write_configuration_frames",
                        lambda *a: (write(*a), m.window._mark_dirty()))
    _quiet(m.run_anneal)
    assert m._needs_live_anneal()
