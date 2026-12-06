# Hybrid films

In this page we will see how to build a film whose Hamiltonian changes
from the bottom to the top, and how to resolve its states layer by layer.

A thin film is often a stack of two materials: a magnet grown on a
superconductor, a doped layer on an undoped one, or a strained layer on a
substrate. We want to know how the two parts hybridize and which states
live in which part. We also want to know what appears at the interface.
This mode takes a slab of a 3D lattice, periodic in the $x$ and $y$ directions and
finite along $z$. The film is cut into two to six parts along $z$, and each
part gets its own copy of the single-particle terms.

## Setting up the film

The Geometry tab offers four 3D lattices: Diamond, Cubic, Pyrochlore and
Hyperhoneycomb. Thickness is the number of unit cells stacked along $z$, and
Supercell repeats the unit cell in the plane. The Modify geometry tab and
the structure views work as in every other mode, see
[Geometry](../geometry.md).

The Single particle tab starts with a Number of parts menu, from 2 to 6, and
shows one tab per part. The way we do this is by cutting the film along $z$
into slabs of equal thickness, centered on the middle of the film. Part 1 is
the bottom slab, with the lowest $z$, and the last part is the top slab.
Values typed in a part are kept when you lower the number of parts and raise
it again.

An onsite term takes the value of the part where the site sits. A hopping
term takes the value of the part where the middle of the bond sits. The
change from one part to the next is abrupt, meaning that there is no smooth
profile between them. Every part has the same fields:

- Strain: changes the first-neighbor hopping $t$ of the bonds along $z$ to
  $t(1+\varepsilon)$, while the bonds tilted away from $z$ keep their
  hopping. Use it for a layer that is compressed or stretched across the
  film.
- Fermi energy: shifts the onsite energy of the part, so a positive value
  moves its bands up. Use it for a band offset between two materials.
- Exchange field: a vector $(J_x,J_y,J_z)$ written as three numbers, the
  spin splitting of a magnetic layer.
- Rashba: the spin-orbit coupling of a part with broken mirror symmetry,
  for instance the layer at a surface.
- Kane-Mele: the intrinsic spin-orbit coupling of a honeycomb-type lattice.
- Haldane: a complex second-neighbor hopping that breaks time-reversal
  symmetry.
- Anti-Haldane: the Haldane hopping with opposite sign on the two
  sublattices. On the honeycomb lattice it shifts the two valleys in opposite
  directions in energy and opens no gap.
- Sublattice imbalance: opposite onsite energies on the two sublattices.
- Antiferromagnetism: opposite exchange fields on the two sublattices.
- swave pairing: an onsite superconducting order parameter, for a
  superconducting layer under a normal or magnetic one.

The formula of each term is shown next to its field, and
[Hamiltonian terms](../reference/terms.md) gives the convention of each one.
The interactions of the Many-body interactions tab are not split into parts:
one value acts over the whole film, see
[Self-consistent mean field](../scf.md).

![The hybrid film page](../img/hybridfilm/page.png)

*The hybrid film page on the Diamond lattice: the number of parts and the
terms of Part 1 on the left, with Strain on top.*

## Calculations

Each button is described in [Calculation buttons](../reference/buttons.md),
and [Running a calculation](../running.md) explains what happens on a click.

- Structure: the film in 2D, with the lower and the upper half in two
  colors, or in 3D. Supercell repeats the cell in the plane for the picture.
- Bands: the band structure along a path of the 2D Brillouin zone, colored
  by the operator you pick: Interface, $z$ position, the spin components
  (spinful or Nambu only) or the valley (Hyperhoneycomb only). The $z$
  position tells in which part a band lives, and Interface weights the
  sites within a distance of 2 from the middle of the film.
- DOS Bands: the band structure broadened into a map of the k-resolved
  density of states, computed by exact diagonalization along the path, with
  the smearing as the width of a Lorentzian. Note that the KPM scale and the
  number of vectors have no effect.
- DOS: the total density of states, with only the smearing to set.
- LDOS: a map of the local density of states as a function of energy, with
  one row per site of the unit cell. The rows follow the site index, which
  for the Cubic film runs from the bottom layer to the top layer, even if
  the axis is labeled $z$ position. This is the tab that shows the parts
  best.
- Topology 2D: the Chern number, the $\mathbb{Z}_2$ invariant, the Berry
  curvature over the Brillouin zone and along a path, optionally for one
  sector of an operator ($S_z$ or valley). The Chern number is tied to the
  Hall conductivity of the film, in units of $e^2/h$.
- SDOS: the film is made semi-infinite along its second in-plane
  direction. We get the k-resolved density of states at its side edge and
  in its bulk, along the first in-plane direction. The edge states of a
  topological film appear here. Number of points sets both the energies and
  the k-points, and the smearing follows from them.
- Site DOS: click a site, or draw a lasso around several, to get the
  density of states there.
- Magnetism: the magnetic moment of each site,
  $\mathbf m(\mathbf r)=\sum_n\langle\Psi_n\rvert\boldsymbol{\sigma}_{\mathbf r}\lvert\Psi_n\rangle$
  summed over the occupied states, so a fully polarized electron gives 1.
  After a mean-field solution it is the moment of the self-consistent state,
  and with only an applied exchange field it is the spin polarization this
  field induces. It needs a spinful or Nambu Hamiltonian. The mean-field loop itself is started with Solve SCF in the
  Many-body interactions tab, see [Self-consistent mean field](../scf.md).

## A band offset between two halves

As a reference, let us take the simplest heterostructure, a cubic film
with a band offset. The bands of the lower half are shifted up, and the
bands of the upper half are shifted down. The settings are: Cubic,
Thickness 6, Supercell 1, Hamiltonian type Spinless, Number of parts 2,
Fermi energy $1.5$ in Part 1
and $-1.5$ in Part 2, every other term at zero.

The Bands tab with Operator $z$ position and 40 k-points gives this band
structure.

![Bands of a cubic film with a band offset](../img/hybridfilm/bands-zposition.png)

*Band structure of a six-layer cubic film with Fermi energy $1.5$ in the
bottom half and $-1.5$ in the top half, colored by the $z$ position of each
state. Energies in units of the hopping $t$.*

There are six bands, one per layer. The three blue bands live in the
bottom half and sit higher in energy. The three red bands live in the top
half and sit lower. This means that the offset of $3\,t$ between the parts
is larger than the hopping that mixes them. With a smaller offset the
colors mix, since the states spread over both parts.

The LDOS tab with Energy window $6$, Number of energies 120, Number of
k-points 30 and Smearing $0.3$ gives the same physics in real space.

![Local DOS across a cubic film with a band offset](../img/hybridfilm/slab-ldos.png)

*Local density of states of the same film as a function of energy, one row
per site, from the bottom layer at 0 to the top layer at 5.*

The weight of the bottom layers is shifted to positive energies, the weight
of the top layers to negative energies, and the change happens in the
middle of the film. An STM tip on the bottom or on the top surface would
measure the first or the last row of this map. The bright streaks along
the energy axis are the van Hove peaks of the subbands, one subband per
layer of each half. The dark spots at $E\approx 1.5\,t$ in row 1 and at
$E\approx -1.5\,t$ in row 4 are real too: the middle layer of each half has
no weight on the middle subband of that half. Note that Number of k-points
counts random k-points, not a mesh, so the map changes a little from one
run to the next. With few k-points it is dominated by this noise, so
increase Number of k-points before you lower Smearing.

## What to watch for

- Strain acts only on the bonds along $z$. The Pyrochlore film has no such
  bond, so Strain does nothing there.
- Kane-Mele is shown on Diamond, where it is the spin-orbit coupling of the
  Fu-Kane-Mele topological insulator, and on Hyperhoneycomb. Haldane and
  Anti-Haldane give nothing on these lattices, so they are not shown. Sublattice imbalance and
  Antiferromagnetism are shown only on Diamond and Hyperhoneycomb, the
  lattices with two sublattices. The same rule hides them in every part
  tab, including the tabs of parts 3 to 6.
- Exchange field, Rashba, Kane-Mele and Antiferromagnetism are shown only
  for a spinful or Nambu Hamiltonian, and swave pairing only for Nambu, see
  [Spinless, spinful and Nambu](../hamiltonian-type.md).
- The DOS tab always covers energies from $-3.1\,t$ to $3.1\,t$. The
  bands of a cubic film span roughly $\pm 6\,t$, so the DOS cuts them.
  Use the LDOS map with a wide Energy window to see the whole spectrum.
- The defaults of the LDOS tab, an Energy window of $0.5$ with Smearing
  $0.01$ and 20 k-points, look only close to the Fermi energy. For a map of
  the whole band, widen the window and raise the smearing, or the map will
  show the discrete k-points as stripes.
- The cost grows with the number of sites in the cell, Thickness times the
  sites of the 3D cell. Pyrochlore and Hyperhoneycomb have several sites per
  cell, so start with a thin film and a small k-mesh there.
- Number of k-points of the Topology 2D tab is the total size of the mesh,
  so 400 means a 20 by 20 mesh. The $\mathbb{Z}_2$ invariant needs a gap at
  the Fermi energy, and the Chern number is only quantized when the film is
  gapped, and without an operator. The title of the Chern plot gives the
  value with three decimals, so a value such as $0.94$ from a coarse mesh
  shows as it is. With an operator the title reads "Sz-weighted Berry flux"
  or "Valley-weighted Berry flux", since that integral is not quantized.
- The structure plot colors the lower and the upper half, not the parts,
  so with more than two parts it does not show where each part starts.
