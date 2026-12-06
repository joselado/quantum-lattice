# The pyqula code tab

In this page we will see how a page of the application turns into a short
pyqula script. A model built with the mouse can then be run, changed and
extended in Python.

## What it generates

Every Hamiltonian of Quantum Lattice is built by the pyqula library. The
**pyqula code** sub-tab of "Terms in the Hamiltonian" shows the pyqula calls
that build the Hamiltonian the page describes at this moment. It is
available in the Islands, Ribbons and Sheets modes.

![The pyqula code tab of the Sheets mode](img/general/wf_pyqula_code.png)

*The pyqula code tab for the default honeycomb lattice of the Sheets mode, with Refresh and Copy at the bottom.*

The script follows the order of the page. It builds the geometry from the
lattice and the supercell, and removes atoms as the Modify geometry tab does.
Then it creates the Hamiltonian with the hoppings and the Hamiltonian type,
and adds the single-particle terms. Only the terms set away from zero
appear, so the script lists what is active and nothing else. A term hidden by the lattice
or by the Hamiltonian type is left out too, even if its field still holds a
value. Note that the buttons do not always do the same: a Haldane,
anti-Haldane, Kane-Mele or anti-Kane-Mele value left in a field hidden by the
lattice still enters the calculation on Kagome or Lieb, so there the script
and the window disagree. The rules are in [Spinless, spinful and Nambu](hamiltonian-type.md). If the
mean-field switch is on, the script ends with the self-consistent solve. It
uses the same interactions, initial guess, filling and convergence settings
as the **Solve SCF** button.

The text is updated every time you open the tab. **Refresh** updates it
again, and **Copy** puts it on the clipboard.

## An example

For concreteness, let us take the honeycomb lattice of the Sheets mode, set
$U=3$ in the many-body interactions and leave everything else at its
default. Setting $U$ turns the mean-field switch on, so the tab shows

```python
from pyqula import geometry

g = geometry.honeycomb_lattice()
g = g.supercell(1, store_primal=True)
g = g.clean(iterative=True)

h = g.get_hamiltonian(has_spin=True, tij=[1.0])
h.turn_dense()

# --- self-consistent mean field (SCF) ---
from pyqula import meanfield, scftypes
mf = scftypes.guess(h, mode='antiferro')
filling = 0.5 % 1.
# keep the last iteration if the loop stops at maxiter, as the window does
scf = meanfield.VJinteraction(h, check_convergence=False,
    nk=10, filling=filling, U=3.0, V1=0.0, V2=0.0, J1=0.0, J2=0.0, J3=0.0, mf=mf, mix=0.9, tol=1e-05, verbose=1, maxiter=100, use_jax=True, solver='linear_mixing')
h = scf.hamiltonian
h.save()
```

The line `g.clean(iterative=True)` is the "Remove single bonds" switch of
the Modify geometry tab, on by default. `check_convergence=False` keeps the
last iteration when the loop reaches `maxiter`, as the window does. After the
last line, `h` is the self-consistent Hamiltonian, and `h.save()` writes it
to the current folder.

At half filling and $U=3$ the loop converges to a Neel antiferromagnet. The
two sublattices carry opposite magnetizations, so `h.get_magnetization()`
returns $z$ components of roughly $+0.44$ and $-0.44$. `h.get_gap()`
gives a gap of roughly $1.3$ in units of the hopping. This is
the gap that the bands of the window show for the same parameters, and the
one a tunneling spectrum would measure.

## How to run it

Paste the script into a Python file, and run it with an interpreter where
pyqula is installed. From there on it is plain pyqula, so you can add any
calculation of the library at the end. For example

```python
(k,e) = h.get_bands() # band structure along the default k-path
(es,ds) = h.get_dos() # density of states
```

The pyqula user guide, at https://joselado.github.io/pyqula/, describes
these calls and their keywords.

## What it does not reproduce

The script builds the Hamiltonian and nothing else.

- **The calculations**: the buttons of the calculation tabs and their
  settings, such as the k-path, the energy window or the broadening, are not
  in the script. Add the pyqula call you need, as above.
- **The plots**: the plotting style of the application is not included.
- **The parallel setting**: the Parallel execution switch of the sidebar is
  not written. In a script, pyqula runs on one core unless you ask for more.
- **The other modes**: only Islands, Ribbons and Sheets have this tab.
- **The solver line**: `use_jax=True` and `solver=...` only appear when the
  jax package is installed and the Hamiltonian is not Nambu. The installer
  sets up jax, but an older installation can miss it. On a machine without
  jax, remove the two keywords, and the loop uses the plain mixing.
- **The atom selection**: removed atoms are written as a list of indices of
  the geometry before removal. They are correct for this lattice and
  supercell, and point to other atoms if you change either in the script.
