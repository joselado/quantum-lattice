# Quantum Lattice

In this page we will now see what Quantum Lattice is, what it computes, and how this
guide is organized.

Quantum Lattice is a desktop application for tight-binding and mean-field
calculations of electrons on lattices. We pick a lattice, we set the
parameters of the Hamiltonian in form fields, and we press a button to compute
and plot an observable, without writing any code. Every calculation is done by
[pyqula](https://github.com/joselado/pyqula), a Python library for
tight-binding models, so what the application computes is exactly what pyqula
computes. The [pyqula guide](https://joselado.github.io/pyqula/) gives the
formulas behind each quantity, and is the place to go when we want to script a
calculation that the interface does not offer.

![The home page of Quantum Lattice](img/general/start_shell_home.png)

*The window at launch: the sidebar on the left, and the home page with one
button per mode, grouped as in the sidebar.*

## What it computes

The simplest calculation is a band structure, the single-particle energies
along a path in the Brillouin zone, which is what ARPES measures. From the
same Hamiltonian the application gives the density of states, which tunneling
spectroscopy measures, and its spatial resolution, the local density of
states, which is what STM measures site by site. It also gives Fermi surfaces,
quasiparticle interference maps, and band structures colored by an operator
such as the spin, the valley or the sublattice.

For topological matter we get the Berry curvature, the Chern number, which
fixes the quantized Hall conductivity, and the $Z_2$ invariant of a
time-reversal symmetric insulator. For interacting electrons the application
solves the self-consistent mean-field equations. In this way magnetism, charge
order or superconductivity emerge from a Hubbard-like interaction, rather
than being put in by hand. Spinless, spinful and Nambu Hamiltonians are all
supported, the last one for superconductors in the Bogoliubov-de Gennes
formalism.

The systems go from finite islands to ribbons, sheets and 3D crystals. They
also include twisted and multilayer graphene, transition metal
dichalcogenides, and single impurities embedded in an infinite host. Other
modes treat hybrid structures with different parameters in each part,
Hofstadter butterflies, a heavy fermion Kondo lattice and spin spirals.
Finally there are two classical models, a lattice gas and an Ising model.

## The map of this guide

The guide has four parts.

- [Getting started](install.md) installs the application, walks through
  [a first calculation](first-calculation.md) on a honeycomb lattice, and
  describes [the window](interface.md), its sidebar and its switches.
- [Using the interface](geometry.md) explains what every mode shares: the
  [geometry](geometry.md), the choice between
  [spinless, spinful and Nambu](hamiltonian-type.md) Hamiltonians, the
  [self-consistent mean field](scf.md), [running a calculation](running.md),
  [saving your work](saving.md), and [the pyqula code tab](pyqula-code.md),
  which writes the Python script equivalent to the terms we set.
- [Modes](modes/index.md) has one page per mode, with what is special about
  it and a result it is made for.
- [Reference](reference/terms.md) lists every
  [Hamiltonian term](reference/terms.md) and every
  [calculation button](reference/buttons.md), and collects
  [troubleshooting](reference/troubleshooting.md) advice.

If you are new to the application, read [Installation](install.md),
then [A first calculation](first-calculation.md). Everything else can be read
in any order.
