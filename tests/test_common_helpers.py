"""Direct calls into common.py's calculation helpers on tiny Hamiltonians,
through a DictForm accessor instead of a built page.

test_handlers.py clicks real buttons on real pages, which is the faithful
check but costs seconds per button; the buttons here take tens of seconds
each at their page defaults. What broke in them was the call contract -
the keyword names handed to pyqula, and the accessor methods a helper
expects - which a tiny system exercises just as well:

  - get_multildos()/get_interactive_ldos() passed es=/numw=, which the old
    pyqula swallowed (so the energy window was silently the default) and
    the current one rejects; they are energies=/num_bands=.
  - impurity_embedding/ribbon_embedding handed their page object to
    get_embedding_ldos(), which then needed get_array() - a method only
    qtwrap and DictForm had.
  - a 3d density of states at the page's default of 1000 k-points per
    direction built a 10**9-point mesh and ran the machine out of memory.
  - an SCF that hit its iteration cap surfaced as "'NoneType' object has
    no attribute 'save'", and the Z2 invariant of a metal as a numpy
    array-shape error.
"""
import os

import numpy as np
import pytest

from pyqula import geometry
from interfacetk import common, qtwrap
from interfacetk.dictform import DictForm


class Form(DictForm):
    """A DictForm built from plain keyword values, plus the one shell-wide
    setting (serial/parallel) the helpers read from qtwrap itself."""
    def __init__(self, **fields):
        super().__init__({k: {"type": "line", "value": v} for k, v in fields.items()})
    def is_parallel_execution(self):
        return False


@pytest.fixture(autouse=True)
def _scratch(tmp_path, monkeypatch):
    """Run each helper in its own folder, without launching ql-* plots."""
    monkeypatch.chdir(tmp_path)
    scripts = []
    monkeypatch.setattr(common, "execute_script", lambda c, background=True: scripts.append(c))
    return scripts


def _honeycomb(has_spin=False):
    return geometry.honeycomb_lattice().get_hamiltonian(has_spin=has_spin)


def test_multildos_passes_the_energy_window(_scratch):
    h = _honeycomb()
    common.get_multildos(h, Form(multildos_ewindow="0.5", multildos_nrep="1",
        multildos_nk="1", multildos_numw="4", multildos_delta="0.1",
        basis_ldos="Tight binding", ratomic_ldos="1.0"))
    names = open("MULTILDOS/MULTILDOS.TXT").read().split()
    energies = [float(n.split("_")[1]) for n in names]
    assert np.isclose(min(energies), -0.5) and np.isclose(max(energies), 0.5)
    assert _scratch == ["ql-multildos "]


def test_interactive_ldos_passes_the_energy_window():
    h = _honeycomb()
    common.get_interactive_ldos(h, Form(window_ldos="0.3", nsuper_ldos="1",
        nk_ldos="1", ne_ldos="3", delta_ldos="0.1"))
    names = open("MULTILDOS/MULTILDOS.TXT").read().split()
    assert len(names) == 3
    assert np.isclose(max(float(n.split("_")[1]) for n in names), 0.3)


def test_page_accessor_surface_matches_qtwrap():
    # a page (qtwrap._AppBase) and a DictForm both stand in for qtwrap as
    # the `window` a common.py helper reads from
    for name in ["get", "getbox", "get_array", "is_checked"]:
        assert callable(getattr(qtwrap, name))
        assert callable(getattr(qtwrap._AppBase, name, None)), name
        assert callable(getattr(DictForm, name, None)), name


def test_embedding_ldos_runs():
    g = geometry.honeycomb_lattice()
    h = common.build_embedding_hamiltonian(g, Form(exchange="0.0,0.0,0.0",
        lattice="Honeycomb"))
    common.get_embedding_ldos(h, Form(nsuper_impurity="1",
        impurity_potential="1.0", impurity_exchange="0.0,0.0,0.0",
        energy_embedding_ldos="0.0", delta_embedding_ldos="0.5",
        ncells_embedding_ldos="1"))
    assert os.path.exists("LDOS.OUT")


def test_kmesh_guard():
    common.check_kmesh(1000, 2, "density of states") # 10**6: allowed
    common.check_kmesh(10**9, 0, "density of states") # 0d: no mesh at all
    with pytest.raises(ValueError, match=r"1000\^3 = 1e\+09 k-points .* Use 100 or less"):
        common.check_kmesh(1000, 3, "density of states")


def test_3d_dos_refuses_a_runaway_mesh_before_computing():
    h = geometry.cubic_lattice().get_hamiltonian(has_spin=False)
    with pytest.raises(ValueError, match="per direction"):
        common.get_dos(h, Form(dos_nk="1000", dos_delta="0.1", dos_ewindow="1.0",
            dos_operator="None", dos_mode="ED"))
    assert not os.path.exists("DOS.OUT")


def test_unconverged_scf_is_kept_with_a_warning():
    # through a DictForm (a subprocess calculation), the warning is left in
    # the scratch dir for run_calculation_subprocess() to show
    h = _honeycomb(has_spin=True)
    common.solve_scf(h, Form(scf_initialization="antiferro", nk_scf="2",
        U="3.0", V1="0.0", V2="0.0", J1="0.0", J2="0.0", J3="0.0",
        filling_scf="0.5", extra_electron="0.0", mix_scf="0.1",
        smearing_scf="0.01", scf_maxite="1", scf_solver="linear_mixing"))
    assert os.path.exists("hamiltonian.pkl")
    title, content = open(qtwrap.WARNINGS_FILE).read().strip().split("\t")
    assert title == "SCF not converged"
    assert "stopped after 1 iterations" in content


def test_z2_of_a_metal_says_so():
    h = geometry.square_lattice().get_hamiltonian(has_spin=True)
    with pytest.raises(ValueError, match="needs a gap at the Fermi level"):
        common.get_z2(h, Form(topology_nk="16"))


def test_subprocess_warnings_are_shown_once(tmp_path, monkeypatch):
    # run_calculation_subprocess() shows the warnings its child left in the
    # scratch dir - only that child's: a file left by an earlier child that
    # warned and then failed is cleared before launching the next one
    import subprocess
    from _handler_harness import import_mode, activate
    m = import_mode("1d")
    activate(m)
    shown = []
    monkeypatch.setattr(qtwrap, "notify_warning", lambda p, t, c: shown.append(t))
    scratch = str(tmp_path)
    def child(warns):
        class Proc:
            def __init__(self, cmd, cwd, **kw):
                if warns:
                    with open(os.path.join(cwd, qtwrap.WARNINGS_FILE), "a") as f:
                        f.write("Fresh\tfrom this run\n")
            def wait(self): return 0
        return Proc
    open(os.path.join(scratch, qtwrap.WARNINGS_FILE), "w").write("Stale\tfrom a failed run\n")
    monkeypatch.setattr(subprocess, "Popen", child(warns=False))
    qtwrap.run_calculation_subprocess("unused", "solve_scf", scratch)
    assert shown == []
    monkeypatch.setattr(subprocess, "Popen", child(warns=True))
    qtwrap.run_calculation_subprocess("unused", "solve_scf", scratch)
    assert shown == ["Fresh"]
    assert not os.path.exists(os.path.join(scratch, qtwrap.WARNINGS_FILE))


def test_spin_projected_dos_without_spin_terms():
    # get_dos() used to reduce() before building the operator, which drops
    # the spin of a Hamiltonian with no spin term set - so Sz failed
    h = _honeycomb(has_spin=True)
    common.get_dos(h, Form(dos_nk="4", dos_delta="0.2", dos_ewindow="1.0",
        dos_operator="Sz", dos_mode="ED"))
    assert os.path.exists("DOS.OUT")


def test_spin_operator_on_a_reduced_hamiltonian():
    # hofstader1d reduce()s the Hamiltonian it builds; a spin operator then
    # needs a spinful copy, and the cached original must stay untouched
    h = _honeycomb(has_spin=True).reduce()
    assert not h.has_spin
    h2 = common.hamiltonian_for_operator(h, "Sz")
    assert h2.has_spin and not h.has_spin
    common.get_operator(h2, "Sz")
    assert common.hamiltonian_for_operator(h, "IPR") is h


def test_spin_only_calculations_explain_a_spinless_hamiltonian():
    h = _honeycomb(has_spin=False)
    with pytest.raises(ValueError, match="Choose Spinful or Nambu"):
        common.show_exchange(h, Form(magnetization_plot_mode="2D"))


def test_embedding_sweep_runs():
    # pyqula integrates the host itself (adaptive in 2D), so the sweep
    # reads no k-mesh field; it used to, and a fractional one crashed
    g = geometry.honeycomb_lattice()
    h = common.build_embedding_hamiltonian(g, Form(exchange="0.0,0.0,0.0",
        lattice="Honeycomb"))
    common.get_embedding_ldos_sweep(h, Form(nsuper_impurity="1",
        impurity_potential="1.0", impurity_exchange="0.0,0.0,0.0",
        energy_window_embedding_ldos_sweep="0.5", num_energies_embedding_ldos_sweep="2",
        delta_embedding_ldos_sweep="0.5", ncells_embedding_ldos_sweep="1"))
    assert os.path.isdir("MULTILDOS")


def test_z2_of_a_kagome_metal_says_so():
    # here the Wilson loop dies in a matmul rather than an SVD
    h = geometry.kagome_lattice().get_hamiltonian(has_spin=True)
    with pytest.raises(ValueError, match="needs a gap at the Fermi level"):
        common.get_z2(h, Form(topology_nk="16"))


def test_hamiltonian_with_an_attached_method_is_saved_for_a_script():
    # pyqula's heavy-fermion builder attaches add_kondo as a bound method,
    # and such a pickle couldn't be loaded by ql-site-dos
    import pickle, types
    h = _honeycomb()
    h.add_kondo = types.MethodType(lambda self, JK: None, h)
    common.save_for_script(h, "H.pkl")
    with open("H.pkl", "rb") as f:
        loaded = pickle.load(f)
    assert np.allclose(loaded.intra, h.intra)
    assert hasattr(h, "add_kondo") # the original keeps it


def test_fermi_surface_plot_reads_the_dos_of_its_own_folder():
    """pyqula's batched Fermi surface writes its DOS as
    MULTIFERMISURFACE/DOS.OUT, not ./DOS.OUT. ql-multifermisurface must
    read it there: in a fresh scratch folder ./DOS.OUT does not exist, and
    after a Show DOS click it holds that other DOS."""
    import os
    path = os.path.join(os.path.dirname(__file__), "..", "utilities", "ql-multifermisurface")
    src = open(path).read()
    assert 'np.genfromtxt(folder+"/DOS.OUT")' in src
    assert 'np.genfromtxt("DOS.OUT")' not in src


def test_scf_held_by_a_structural_cause_says_why():
    """When pyqula records what held an unconverged loop (scf.held_by: a
    paired state's chemical potential, T=0 steps, ...), more iterations
    cannot help, so the warning gives pyqula's reason instead of the
    max-iterations advice."""
    class SCF:
        converged = False; held_by = "stop_file"; held_message = None
        iterations = 7; residual = 1.0; tol = 1e-6
        charge = charge0 = charge_residual = None
    common.warn_if_scf_unconverged(SCF(), Form(scf_maxite="100"))
    title, content = open(qtwrap.WARNINGS_FILE).read().strip().split("\t")
    assert title == "SCF not converged"
    assert "STOP file" in content and "Raise Max" not in content


def test_iets_ldos_refuses_a_large_island():
    """The real-space IETS costs the fifth power of the number of sites,
    so an island above the limit is refused with a time estimate before
    pyqula starts, rather than running for hours."""
    from pyqula import islands
    g = islands.get_geometry(n=6, nedges=6, rot=0., geo=geometry.honeycomb_lattice())
    assert len(g.r) > common.IETS_LDOS_MAX_SITES
    h = g.get_hamiltonian(has_spin=True)
    with pytest.raises(ValueError, match="fifth power of the number of sites"):
        common.get_iets_ldos(h, Form(window_iets="1.0", delta_iets="0.05"))
    # just above the limit the estimate is minutes, never "0 hours"
    g = islands.get_geometry(n=4, nedges=6, rot=0., geo=geometry.honeycomb_lattice())
    with pytest.raises(ValueError, match=r"roughly [1-9]\d* minutes"):
        common.get_iets_ldos(g.get_hamiltonian(has_spin=True),
                             Form(window_iets="1.0", delta_iets="0.05"))


def test_multildos_without_a_state_count_asks_for_all_states():
    """Only tbg has the number-of-states field; elsewhere it reads 0, and
    num_bands=0 asked pyqula for no states at all."""
    seen = {}
    class H:
        def reduce(self): return self
        def get_multildos(self, **kwargs): seen.update(kwargs)
    common.get_multildos(H(), Form(multildos_ewindow="1.0", multildos_nrep="1",
        multildos_nk="1", multildos_delta="0.1", basis_ldos="Real space atomic orbitals",
        ratomic_ldos="1.0"))
    assert seen["num_bands"] is None


def test_scf_held_by_the_charge_keeps_the_iteration_advice():
    """For a charge that did not settle, pyqula itself advises more
    iterations or a smaller mixing, so the usual warning stays."""
    class SCF:
        converged = False; held_by = "charge"
    common.warn_if_scf_unconverged(SCF(), Form(scf_maxite="100"))
    title, content = open(qtwrap.WARNINGS_FILE).read().strip().split("\t")
    assert "Raise Max iterations" in content


@pytest.mark.parametrize("text", ["0.3", "cos(r[0])", "np.cos(r[0])", "0.2*r[0]"])
def test_dictform_reads_a_field_like_the_page(text):
    from _handler_harness import activate, import_mode, set_field
    m = import_mode("1d")
    activate(m)
    set_field(m, "mAB", text)
    page, child = qtwrap.get("mAB"), Form(mAB=text).get("mAB")
    r = [0.7, 0., 0.]
    assert callable(page) == callable(child) == (text != "0.3")
    if callable(page): assert page(r) == child(r) != 0.0
    else: assert page == child == 0.3


@pytest.mark.parametrize("text", ["nonsense(", "import os", "coss(r[0])", ""])
def test_dictform_warns_once_on_a_bad_field(text):
    form = Form(mAB=text)
    assert form.get("mAB") == form.get("mAB") == 0.0
    lines = open(qtwrap.WARNINGS_FILE).read().splitlines()
    assert lines == ["Invalid value\t" + qtwrap.invalid_value_text("mAB", text, 0.0)]


def test_dictform_is_silent_on_a_missing_field():
    assert Form().get("mAB") == 0.0 and Form().get("mAB", default=None) is None
    assert not os.path.exists(qtwrap.WARNINGS_FILE)


def test_1d_mean_field_warns_on_a_typo(monkeypatch):
    # through the real child process: the solve runs with the default value
    # of the field, and the page shows the same warning as any other button
    from _handler_harness import activate, import_mode, run_button, set_field
    m = import_mode("1d")
    activate(m)
    shown = []
    monkeypatch.setattr(qtwrap, "notify_warning", lambda p, t, c: shown.append((t, c)))
    for name, value in [("ribbon_width", "2"), ("nk_scf", "4"), ("U", "0.0"),
                        ("rashba", "coss(r[0])")]:
        set_field(m, name, value)
    run_button(m, "solve_scf")
    assert os.path.exists("hamiltonian.pkl")
    assert ("Invalid value", qtwrap.invalid_value_text("rashba", "coss(r[0])", 0.0)) in shown


@pytest.mark.parametrize("mode", ["0d", "1d", "2d", "3d", "multilayergraphene"])
def test_rashba_takes_a_formula(mode):
    # 1d, 3d and multilayergraphene compared the field with zero through abs(), which fails on
    # a function; pyqula evaluates it at the middle of each bond
    from _handler_harness import activate, import_mode, set_field
    m = import_mode(mode)
    activate(m)
    def bloch(text):
        set_field(m, "rashba", text)
        h = m.initialize()
        return np.array(h.get_hk_gen()([0.13, 0.21, 0.34]))
    zero, number = bloch("0.0"), bloch("0.3")
    assert np.allclose(bloch("0.3+0*r[0]"), number)  # a constant formula is the number
    varying = bloch("0.3*cos(r[0])")
    assert np.allclose(varying, varying.conj().T)
    assert not np.allclose(varying, zero) and not np.allclose(varying, number)


def test_formula_reaches_the_1d_mean_field(monkeypatch):
    # the 1d Solve SCF runs in a child process, whose accessor had a parser
    # without the numpy names: cos(r[0]) became 0.0 there, with no warning
    from _handler_harness import activate, import_mode, run_button, set_combo, set_field
    from pyqula import hamiltonians
    m = import_mode("1d")
    activate(m)
    set_combo(m, "lattice", "Honeycomb zigzag")
    for name, value in [("ribbon_width", "2"), ("nsuper", "1"), ("nk_scf", "4"),
                        ("U", "0.0"), ("mAB", "cos(r[0])")]:
        set_field(m, name, value)
    bare = m.initialize()
    run_button(m, "solve_scf")
    solved = hamiltonians.load("hamiltonian.pkl")
    onsite = [np.real(np.diag(np.array(h.get_multicell().get_dict()[(0, 0, 0)]))) for h in (bare, solved)]
    assert np.ptp(onsite[0]) > 0.5
    assert np.allclose(onsite[0] - onsite[0][0], onsite[1] - onsite[1][0], atol=1e-3)
