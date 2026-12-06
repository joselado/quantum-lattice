"""The physics the review of 6 December 2026 found wrong, checked on small
systems: each test computes what the button should give and compares.

- A honeycomb-only term (Haldane, Kane-Mele, ...) whose field is hidden for
  the lattice adds nothing, while on Honeycomb it does.
- Show magnetism writes the moment <sigma> of each site, not the magnetic
  term of the Hamiltonian, which is in energy units and, after a mean-field
  loop, opposite to the moment.
- The 2d parameter sweep over Jx, Jy, Jz changes the exchange field.
- The huge_0d KPM scale holds the whole spectrum.
- heavyfermion's "exchange" field, the hopping of the localized band,
  carries the kexchange tooltip and no Zeeman formula.
"""
import contextlib
import io
import os

import numpy as np
import pytest

from _handler_harness import import_mode, set_combo, set_field, activate, run_button
from interfacetk import common, latticeterms
from pyqula import geometry, meanfield


def _spectrum(h):
    hk = h.get_hk_gen()([0.23, 0.11, 0.])
    hk = hk.todense() if hasattr(hk, "todense") else hk
    return np.linalg.eigvalsh(np.array(hk))


def test_hidden_haldane_adds_nothing():
    for lattice, acts in [("Kagome", False), ("Lieb", False), ("Honeycomb", True)]:
        g = {"Kagome": geometry.kagome_lattice, "Lieb": geometry.lieb_lattice,
             "Honeycomb": geometry.honeycomb_lattice}[lattice]()
        h0 = g.get_hamiltonian(has_spin=False)
        h = h0.copy()
        latticeterms.add_lattice_term(h, "haldane", 0.2, lattice)
        changed = np.max(np.abs(_spectrum(h) - _spectrum(h0))) > 1e-6
        assert changed == acts, lattice


@pytest.mark.parametrize("lattice,acts", [("Kagome", False), ("Honeycomb", True)])
def test_hidden_haldane_on_the_2d_page(lattice, acts):
    """A value typed on Honeycomb stays in the field after a switch to
    Kagome, where the field is hidden: the page's Hamiltonian ignores it,
    while on Honeycomb it acts."""
    m = import_mode("2d")
    activate(m)
    set_combo(m, "lattice", lattice)
    spectra = []
    for value in ("0.0", "0.2"):
        set_field(m, "haldane", value)
        with contextlib.redirect_stdout(io.StringIO()):
            spectra.append(_spectrum(m.initialize()))
    assert np.allclose(spectra[0], spectra[1]) != acts


def test_magnetism_is_the_moment(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    # a dimer in a Zeeman field at half filling: both spins fill the bonding
    # orbital, so there is no moment, while the field in H is 0.5
    g = geometry.chain().supercell(2)
    g.dimensionality = 0
    h = g.get_hamiltonian(has_spin=True)
    h.add_zeeman([0, 0, 0.5])
    common.write_moments(h, nrep=1)
    assert np.allclose(np.genfromtxt("MAGNETISM.OUT")[:, 5], 0., atol=1e-8)
    # a honeycomb antiferromagnet: the moment is pyqula's <sigma>, and the
    # term in H is -(U/2) times it
    h = geometry.honeycomb_lattice().get_hamiltonian(has_spin=True)
    with contextlib.redirect_stdout(io.StringIO()):
        hs = meanfield.Vinteraction(h, U=4.0, mf="antiferro", nk=8, filling=0.5,
                                    check_convergence=False).hamiltonian
        common.write_moments(hs, nrep=1)
    mz = np.genfromtxt("MAGNETISM.OUT")[:2, 5]
    assert abs(mz[0]) > 0.3 and np.isclose(mz[0], -mz[1])
    assert np.allclose(mz, -np.array(hs.extract("mz"))/2.0, atol=1e-3)


def test_show_magnetism_plots_the_moment_on_the_page(monkeypatch):
    """Through the 2d page's own button: a metal in a Zeeman field, no SCF,
    so the moment is computed on the SCF tab's k-mesh and points along the
    field, unlike the field itself, whose size is the Zeeman energy."""
    m = import_mode("2d")
    activate(m)
    monkeypatch.setattr(common, "execute_script", lambda *a, **k: None)
    set_combo(m, "hamiltonian_type", "Spinful")
    set_field(m, "exchange", "0.0, 0.0, 0.4")
    set_field(m, "nk_scf", "12")
    with contextlib.redirect_stdout(io.StringIO()):
        run_button(m, "show_magnetism")
        h = m.initialize()
        ref = np.array(h.get_magnetization(nk=12))[:, 2]
    mz = np.genfromtxt("MAGNETISM.OUT", ndmin=2)[:len(ref), 5]
    assert np.allclose(mz, ref, atol=1e-6)
    assert np.all(np.abs(mz - 0.4) > 0.1) # not the field


@pytest.mark.parametrize("spin,nambu,site,down,expected", [
    (False, False, 7, False, 7), (True, False, 7, False, 14), (True, False, 7, True, 15),
    (True, True, 7, False, 28), (True, True, 7, True, 29)])
def test_time_evolution_starts_on_the_picked_orbital(spin, nambu, site, down, expected):
    g = geometry.chain().supercell(10)
    g.dimensionality = 0
    h = g.get_hamiltonian(has_spin=spin)
    if nambu: h.setup_nambu_spinor()
    assert common.orbital_index(h, site, down) == expected


def test_chern_title_gives_the_value(tmp_path, monkeypatch):
    """ql-chern titles the map with the value, not int(round(C,1)), which
    turned 0.94 into 0, and names an operator-weighted flux as such."""
    import runpy, sys
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    monkeypatch.chdir(tmp_path)
    x, y = np.meshgrid(np.linspace(0, 1, 4), np.linspace(0, 1, 4), indexing="ij") # y fastest
    np.savetxt("BERRY_CURVATURE.OUT", np.array([x.ravel(), y.ravel(), x.ravel()]).T)
    open("CHERN.OUT", "w").write("0.94")
    monkeypatch.setattr(plt, "show", lambda *a, **k: None)
    script = os.path.join(os.path.dirname(__file__), "..", "utilities", "ql-chern")
    for args, title in [([], "Chern number = 0.940"), (["Valley"], "Valley-weighted Berry flux = 0.940")]:
        monkeypatch.setattr(sys, "argv", [script, "BERRY_CURVATURE.OUT"] + args)
        runpy.run_path(script, run_name="__main__")
        assert plt.gca().get_title() == title
        plt.close("all")


def test_2d_sweep_over_jz_changes_the_exchange(monkeypatch):
    m = import_mode("2d")
    activate(m)
    monkeypatch.setattr(m, "execute_script", lambda *a, **k: None, raising=False)
    monkeypatch.setattr(common, "execute_script", lambda *a, **k: None)
    set_combo(m, "sweep_parameter", "Jz")
    set_combo(m, "sweep_task", "Eigenvalues")
    for name, value in [("sweep_initial", "0.0"), ("sweep_final", "0.6"), ("sweep_steps", "2")]:
        set_field(m, name, value)
    with contextlib.redirect_stdout(io.StringIO()):
        run_button(m, "compute_sweep")
    d = np.genfromtxt("SWEEP.OUT")
    tops = [np.max(np.abs(d[d[:, 0] == p, 1])) for p in (0.0, 0.6)]
    assert tops[1] > tops[0] + 0.5
    assert m.window.exchange.text().replace(" ", "").endswith("0.6")


def test_2d_sweep_menu_has_each_parameter_once():
    m = import_mode("2d")
    items = [m.window.sweep_parameter.itemText(i) for i in range(m.window.sweep_parameter.count())]
    assert len(items) == len(set(items))
    assert {"Jx", "Jy", "Jz", "Rashba"} <= set(items) # Spinful by default


def test_huge_0d_kpm_scale_holds_the_spectrum():
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "interface-pyqt", "huge_0d"))
    import handlers
    from pyqula import islands
    g = islands.get_geometry(n=5, nedges=3, rot=0., geo=geometry.triangular_lattice())
    h = g.get_hamiltonian(has_spin=False)
    h.add_onsite(1.0)
    emax = np.max(np.abs(np.linalg.eigvalsh(np.array(h.intra.todense()
                         if hasattr(h.intra, "todense") else h.intra))))
    assert emax > 6.0 # the old fixed scale did not hold it
    assert handlers.kpm_scale(h) > emax


def test_huge_0d_kpm_dos_matches_exact_diagonalization():
    """The DOS of the huge_0d recipe, rescaled by kpm_scale(), against the
    exact levels broadened the same way: same shape and weight."""
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "interface-pyqt", "huge_0d"))
    import handlers
    from pyqula import islands, kpm, dos
    g = islands.get_geometry(n=4, nedges=6, rot=0., geo=geometry.honeycomb_lattice())
    h = g.get_hamiltonian(has_spin=False)
    h.turn_sparse()
    scale = handlers.kpm_scale(h)
    x = np.linspace(-1/1.1, 1/1.1, 400)
    mus = kpm.full_trace(h.intra/scale, n=600) if hasattr(kpm, "full_trace") else \
          kpm.random_trace(h.intra/scale, n=600, ntries=200)
    y = kpm.generate_profile(mus, x)
    e, ykpm = x*scale, y/scale
    ykpm = dos.convolve(e, ykpm, delta=0.1)
    levels = np.linalg.eigvalsh(np.array(h.intra.todense()))
    yed = np.sum(0.1/np.pi/((e[:, None]-levels[None, :])**2+0.1**2), axis=1)/len(levels)
    cos = np.dot(ykpm, yed)/np.linalg.norm(ykpm)/np.linalg.norm(yed)
    assert cos > 0.98
    assert abs(np.trapezoid(ykpm, e)/np.trapezoid(yed, e) - 1) < 0.05


def test_heavyfermion_exchange_field_is_the_localized_hopping():
    from interfacetk.termtooltips import TERM_TOOLTIPS
    m = import_mode("heavyfermion")
    w = m.window
    assert w.exchange.toolTip() == TERM_TOOLTIPS["kexchange"]
    assert getattr(w, "exchange_image", None) is None
    assert getattr(w.exchange, "_term_highlight", False) # still highlighted when nonzero


@pytest.mark.parametrize("term,lattice,shown", [
    ("kanemele", "Diamond", True),          # the Fu-Kane-Mele model
    ("kanemele", "Pyrochlore", False),
    ("haldane", "Diamond", False),
    ("haldane", "Hyperhoneycomb", False),   # acts on nothing there
    ("antihaldane", "Hyperhoneycomb", False),
    ("antikanemele", "Hyperhoneycomb", False),
    ("kanemele", "Hyperhoneycomb", True),
    ("haldane", "Bilayer graphene AB", True),  # both layers are honeycomb
    ("kanemele", "Bilayer graphene AA", True),
    ("antihaldane", "Bilayer graphene AB", False), # gives exactly 0 there
    ("haldane", "Honeycomb", True),
    ("haldane", "Kagome", False),
])
def test_haldane_type_terms_follow_where_they_act(term, lattice, shown):
    assert latticeterms.term_shown(term, lattice, "Spinful") == shown


def test_kane_mele_acts_on_the_3d_diamond_page():
    m = import_mode("3d")
    activate(m)
    set_combo(m, "lattice", "Diamond")
    set_combo(m, "hamiltonian_type", "Spinful")
    assert not m.window.kanemele.isHidden() or m.window.kanemele.isVisibleTo(m.window)
    spectra = []
    for value in ("0.0", "0.1"):
        set_field(m, "kanemele", value)
        with contextlib.redirect_stdout(io.StringIO()):
            spectra.append(_spectrum(m.initialize()))
    assert not np.allclose(spectra[0], spectra[1])
