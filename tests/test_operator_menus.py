"""Every operator a page's menu offers must be one pyqula builds for the
Hamiltonian that page builds - a menu item that can only ever fail is a
bug. common.get_operator() is where pyqula refuses one (a spin operator on
a spinless Hamiltonian, the hole projector outside Nambu, the Berry
operator outside 2d, ...), so this builds each cheap page's default
Hamiltonian once per Hamiltonian type and resolves every offered item.
tbg is left to test_term_restrictions.py: its Hamiltonian takes seconds.
"""
import contextlib
import io

import pytest
from PySide6 import QtWidgets

from _handler_harness import import_mode, set_combo, activate
from interfacetk import common

MENUS = ["bands_color", "dos_operator", "operator_kdos", "fs_operator",
         "topology_operator", "operator_chern"]
# items a page resolves itself rather than through common.get_operator()
OWN_ITEMS = {"dispersive_electrons", "kondo_sites", "none"}


@pytest.mark.parametrize("mode", ["0d", "1d", "2d", "2dslab", "3d", "hofstader1d",
                                  "multilayergraphene", "impurity_embedding",
                                  "heavyfermion", "tmdc", "spinspiral"])
def test_offered_operators_resolve(mode):
    m = import_mode(mode)
    types = ["Spinless", "Spinful", "Nambu"] if hasattr(m.window, "hamiltonian_type") else [None]
    failures = []
    for htype in types:
        if htype: set_combo(m, "hamiltonian_type", htype)
        activate(m)
        with contextlib.redirect_stdout(io.StringIO()):
            h = m.initialize() if mode != "0d" else m.pickup_hamiltonian()
        for menu in MENUS:
            combo = getattr(m.window, menu, None)
            if combo is None: continue
            for i in range(combo.count()):
                item = combo.itemText(i)
                if item.lower() in OWN_ITEMS: continue
                try:
                    common.get_operator(common.hamiltonian_for_operator(h, item), item)
                except Exception as e:
                    failures.append((htype, menu, item, str(e)[:80]))
    assert not failures, failures


@pytest.mark.parametrize("mode,field,value,bulk,surface", [
    ("1d", "lattice", "Chain", False, False),
    ("1d", "lattice", "Honeycomb zigzag", True, True),
    ("1d", "ribbon_width", "2", False, True), # Square, two rows
    ("1d", "ribbon_width", "3", True, True),
    ("2dslab", "thickness", "1", False, False), # one layer of the cubic lattice
    ("2dslab", "thickness", "4", True, True),
    ("multilayergraphene", "lattice", "A", False, False),
    ("multilayergraphene", "lattice", "AB", False, True),
    ("multilayergraphene", "lattice", "ABC", True, True),
    ("hybridribbon", "lattice", "Chain", False, False),
    ("hybridribbon", "lattice", "Square", True, True),
])
def test_bulk_and_surface_need_extent(mode, field, value, bulk, surface):
    """pyqula's bulk/surface projectors split the sites by y in 1d and by z
    in 2d, and refuse a geometry with no extent along it. Its bulk keeps the
    sites near the middle, so it is empty with only two positions across:
    Surface needs two distinct positions, Bulk three."""
    m = import_mode(mode)
    activate(m)
    if mode == "2dslab": set_combo(m, "lattice", "Cubic")
    if mode == "1d" and field == "ribbon_width": set_combo(m, "lattice", "Square")
    widget = getattr(m.window, field)
    if isinstance(widget, QtWidgets.QLineEdit): widget.setText(value)
    else: set_combo(m, field, value)
    items = [m.window.dos_operator.itemText(i).lower()
             for i in range(m.window.dos_operator.count())]
    assert ("bulk" in items) == bulk and ("surface" in items) == surface, items


@pytest.mark.parametrize("mode", ["0d", "1d", "2d", "3d", "hybridribbon",
                                  "multilayergraphene", "heavyfermion",
                                  "tmdc", "spinspiral"])
def test_offered_dos_operators_compute(mode):
    """The DOS operator menu follows the DOS mode: pyqula's KPM DOS takes
    only projectors, its Green-function DOS exists only in 1d and 2d and
    refuses k-dependent operators. Every operator a page offers under every
    DOS mode it offers must give a DOS, on a tiny energy grid. 2dslab is
    left out: its default film makes the Green-function DOS take over a
    minute, and its rules are those of 2d."""
    from interfacetk.dictform import DictForm
    m = import_mode(mode)
    types = ["Spinless", "Spinful", "Nambu"] if hasattr(m.window, "hamiltonian_type") else [None]
    failures = []
    for htype in types:
        if htype: set_combo(m, "hamiltonian_type", htype)
        activate(m)
        with contextlib.redirect_stdout(io.StringIO()):
            h = m.initialize() if mode != "0d" else m.pickup_hamiltonian()
        modes = [m.window.dos_mode.itemText(i) for i in range(m.window.dos_mode.count())]
        for dmode in modes:
            set_combo(m, "dos_mode", dmode)
            for i in range(m.window.dos_operator.count()):
                item = m.window.dos_operator.itemText(i)
                form = DictForm({"dos_nk": {"type": "line", "value": "4"},
                                 "dos_delta": {"type": "line", "value": "0.5"},
                                 # two energies: the Green-function DOS
                                 # pays per energy, and the call contract
                                 # shows just as well
                                 "dos_ewindow": {"type": "line", "value": "0.2"},
                                 "dos_mode": {"type": "combo", "value": dmode},
                                 "dos_operator": {"type": "combo", "value": item}})
                try:
                    with contextlib.redirect_stdout(io.StringIO()):
                        common.get_dos(common.hamiltonian_for_operator(h, item), form, silent=True)
                except Exception as e:
                    failures.append((htype, dmode, item, str(e)[:80]))
    assert not failures, failures


def test_green_dos_mode_only_in_1d_and_2d():
    """pyqula's Green-function DOS has no 0d or 3d form, so those pages
    do not offer it."""
    for mode, offered in [("0d", False), ("3d", False), ("1d", True), ("2d", True)]:
        m = import_mode(mode)
        items = [m.window.dos_mode.itemText(i) for i in range(m.window.dos_mode.count())]
        assert ("Green" in items) == offered, (mode, items)
