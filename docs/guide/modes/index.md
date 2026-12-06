# Modes

In the following we see every mode of Quantum Lattice, the kind of system it builds and where to read more about it.

A mode is one page of the window. The sidebar and the home page group the modes by physics family, with a short tag such as 0D, MLG or Kondo next to each name. Every quantum mode builds its own geometry, offers the Hamiltonian terms that make sense for that geometry, and has its own set of calculation buttons. The shared workflow, from the geometry to the plot, is the same in all of them and is explained in [Running a calculation](../running.md). A mode is loaded the first time you open it, so the first visit to a page takes a few seconds and later visits are immediate.

![The home page with every mode](../img/general/start_shell_home.png)

*The home page, with one button per mode in the same groups as the sidebar.*

## Multidimensional models

These four modes are the general building blocks, a lattice in zero, one, two or three dimensions. Most other modes are a variation of one of them.

| Mode | What it builds |
|---|---|
| [Islands (0D)](0d.md) | A finite flake cut from a 2D lattice into a polygon, with mean field, an orbital magnetic field, time evolution and the local Chern marker. |
| [Ribbons (1D)](1d.md) | A system periodic in one direction, either a chain or a ribbon cut from a 2D lattice, with edge DOS, band-resolved LDOS and mean field. |
| [Sheets (2D)](2d.md) | A periodic 2D lattice, with topological invariants, Fermi surfaces, QPI, parameter sweeps and the richest mean-field solver. |
| [3D crystals](3d.md) | A periodic 3D lattice (cubic, diamond, pyrochlore, hyperhoneycomb), with surface spectra and mean field. |

## Van der Waals

These modes build layered and moire materials, and very large islands.

| Mode | What it builds |
|---|---|
| [Multilayer graphene](multilayergraphene.md) | A stack of graphene layers with a chosen stacking order (AB, ABC, ...), with interlayer bias, in-plane field and mean field. |
| [Twisted multilayer graphene](tbg.md) | A moire supercell of twisted graphene bilayers, trilayers and tetralayers, or an aligned reference stack, with an optional structural relaxation and kernel polynomial spectra for the large cells. |
| [Transition metal dichalcogenides](tmdc.md) | A built-in model of monolayer NbSe$_2$, with Ising spin-orbit coupling, a charge density wave and s-wave pairing. |
| [Huge islands](huge_0d.md) | Very large islands, a regular polygon cut from a 2D lattice with a chosen number of edges, size and rotation, with the DOS and the LDOS computed by the kernel polynomial method, and the spatially resolved DOS by direct inversion or a set of eigenstates. |

## Embedded impurities

These modes put a single impurity in an otherwise perfect host, without building a large supercell.

| Mode | What it builds |
|---|---|
| [Single impurities (ribbon)](ribbon_embedding.md) | An impurity embedded in an infinite ribbon by the Green's function embedding method, with its local density of states. |
| [Single impurities (sheet)](impurity_embedding.md) | The same embedding for an impurity in an infinite 2D sheet. |

## Hybrid systems

These modes split one structure into parts, and each part has its own copy of the usual terms.

| Mode | What it builds |
|---|---|
| [Hybrid ribbons](hybridribbon.md) | A ribbon whose cross-section is divided into parts with different parameters, for instance a magnetic half and a superconducting half. |
| [Hybrid films](hybridfilm.md) | A film whose thickness is divided into parts with different parameters, for instance a heterostructure of two layers. |

## Misc

| Mode | What it builds |
|---|---|
| [Hofstadter butterflies](hofstader1d.md) | A ribbon or bilayer ribbon in a perpendicular magnetic field, with the spectrum as a function of the flux. |
| [Heavy fermion Kondo lattice](heavyfermion.md) | A Kondo lattice in its mean-field form, a band of conduction electrons hybridized with a band of localized f electrons, with its heavy hybridized bands. |
| [Films](2dslab.md) | A slab of finite thickness cut from a 3D lattice, with surface states, in-plane magnetic field and mean field. |
| [Spin spirals](spinspiral.md) | A chain or a triangular lattice with an imposed conical spin spiral, with its bands and its LDOS along the spiral. |

## Classical models

These two modes are not tight-binding models. They solve a classical statistical model on a lattice by Monte Carlo annealing.

| Mode | What it builds |
|---|---|
| [Lattice gas](latticegas.md) | Classical particles at a fixed filling with neighbor interactions, annealed to their low-energy arrangement. |
| [Ising model](latticeising.md) | Classical Ising spins with neighbor couplings and an external field, relaxed by single spin flips. |
