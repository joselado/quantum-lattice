# Hybrid ribbons

In this page we will see how to build a ribbon whose Hamiltonian changes
across its width, and how to find the states at the boundary between its
parts.

The simplest heterostructure is a ribbon made of two different materials,
joined along its length: a Chern insulator next to a trivial insulator, a
magnet next to a superconductor, or two regions with a different doping. We want
to know which states appear at the boundary between the two parts. They
show up in the band structure and in the local density of states, the
quantity that STM measures. This mode cuts a ribbon into two to six parts
across its width, and each part gets its own copy of the single-particle
terms.

## Setting up the ribbon

The ribbon is periodic along $x$ and finite along $y$. The Geometry tab
offers seven lattices: Honeycomb zigzag, Honeycomb armchair, Square,
Triangular, Kagome, Lieb and Chain. Width is the number of unit cells across
the ribbon, and Supercell repeats the unit cell along the ribbon. The Modify
geometry tab and the structure views work as in every other mode, see
[Geometry](../geometry.md).

The Single particle tab starts with a Number of parts menu, from 2 to 6, and
shows one tab per part. The way we do this is by cutting the ribbon along $y$
into slabs of equal width, centered on the middle of the ribbon. Part 1 is
the slab with the lowest $y$, and the last part is the slab with the highest
$y$. On this page the Part 2 tab comes first in the row, so read the label of
a tab rather than its position. Values typed in a part are kept when you
lower the number of parts and raise it again.

An onsite term takes the value of the part where the site sits. A hopping
term, such as Haldane or Rashba, takes the value of the part where the middle
of the bond sits. The change from one part to the next is abrupt, meaning
that there is no smooth profile between them. Every part has the same fields:

- Fermi energy: shifts the onsite energy of the part, so a positive value
  moves its bands up. Use it for a band offset, as in a junction between two
  doped regions.
- Exchange field: a vector $(J_x,J_y,J_z)$ written as three numbers, the
  spin splitting of a magnet. Use it for a magnetic part.
- Rashba: the spin-orbit coupling of a part with broken mirror symmetry, for
  instance a part on a substrate.
- Kane-Mele: the intrinsic spin-orbit coupling of the honeycomb lattice, a
  quantum spin Hall insulator in that part.
- Haldane: a complex second-neighbor hopping, a Chern insulator in that part.
- Anti-Haldane: the Haldane hopping with opposite sign on the two
  sublattices. It shifts the $K$ and $K'$ valleys in opposite directions in
  energy and opens no gap, so by itself it gives no valley Hall insulator.
- Sublattice imbalance: opposite onsite energies on the two sublattices, a
  trivial gap.
- Antiferromagnetism: opposite exchange fields on the two sublattices.
- swave pairing: an onsite superconducting order parameter, for a
  superconducting part next to a normal or magnetic one.

The formula of each term is shown next to its field, and
[Hamiltonian terms](../reference/terms.md) gives the convention of each one.
The interactions of the Many-body interactions tab are not split into parts:
one value acts over the whole ribbon, see
[Self-consistent mean field](../scf.md).

![The hybrid ribbon page](../img/hybridribbon/page.png)

*The hybrid ribbon page: the number of parts and the per-part terms on the
left, the Geometry tab with a zigzag ribbon on the right.*

## Calculations

The calculation tabs are the usual ones of a ribbon. Each button is
described in [Calculation buttons](../reference/buttons.md), and
[Running a calculation](../running.md) explains what happens on a click.

- Structure: the ribbon in 2D or in 3D, repeated Supercell times along $x$
  for the picture.
- Bands: the band structure along the ribbon, colored by the operator you
  pick. The menu offers the spin components (spinful or Nambu only), the
  valley (honeycomb only) and the sublattice (honeycomb and Lieb). It also
  offers the inverse participation ratio, the position along $x$, $y$ or
  $z$, the Bulk and Surface projectors, the latter for the edges, and the
  electron projector. The hole projector appears for a Nambu Hamiltonian.
- DOS Bands: the band structure broadened into a map of the k-resolved
  density of states, computed by exact diagonalization along the path, with
  the smearing as the width of a Lorentzian. Note that the KPM scale and the
  number of vectors have no effect.
- DOS: the total density of states, with exact diagonalization (ED), Green
  functions or the kernel polynomial method, optionally projected on an
  operator.
- LDOS: the local density of states in real space at several energies, with
  a slider to move between them. Supercell repeats the ribbon along $x$ for
  the picture.
- Site DOS: click a site, or draw a lasso around several, to get the density
  of states there.
- Magnetism: the magnetic moment of each site,
  $\mathbf m(\mathbf r)=\sum_n\langle\Psi_n\rvert\boldsymbol{\sigma}_{\mathbf r}\lvert\Psi_n\rangle$
  summed over the occupied states, so a fully polarized electron gives 1.
  After a mean-field solution it is the moment of the self-consistent state,
  and with only an applied exchange field it is the spin polarization this
  field induces. It needs a spinful or Nambu Hamiltonian. The mean-field loop itself is started with Solve SCF in the
  Many-body interactions tab, see [Self-consistent mean field](../scf.md).

## A domain wall between two Chern insulators

As a reference, let us take a zigzag ribbon with a Haldane hopping of
opposite sign in the two halves. Each half is a Chern insulator, with Chern
number $+1$ in one half and $-1$ in the other. The two Chern numbers
differ by 2, so we expect two chiral states at the boundary between the
halves, the domain wall. On top of this, each outer edge has one chiral
state.

The settings are: Honeycomb zigzag, Width 10, Supercell 1, Hamiltonian type
Spinless, Number of parts 2, Haldane $0.1$ in Part 1 and $-0.1$ in Part 2,
every other term at zero. The Bands tab with 80 k-points and no operator
gives this band structure.

![Bands of a Haldane domain wall](../img/hybridribbon/bands-domain-wall.png)

*Band structure of a zigzag ribbon with Haldane $0.1$ in Part 1 and $-0.1$
in Part 2, energies in units of the hopping $t$.*

The two dark regions are the valence and conduction bands. Both halves
have the same bulk spectrum, since only the sign of the Haldane hopping
changes, and the gap goes from roughly $-0.5\,t$ to $0.5\,t$. Inside the
gap we see bands crossing from the valence band to the conduction band,
meaning that they are the chiral states. The counting above gives four of
them, two at the domain wall and one at each outer edge. The band structure
alone does not say where they live.

For this we use the LDOS tab with Energy window $0.05$, Number of energies 3,
Number of k-points 30, Smearing $0.05$ and Supercell 3. The plot opens at
the lowest energy, $E=-0.05\,t$, inside the gap.

![LDOS of a Haldane domain wall](../img/hybridribbon/ldos-domain-wall.png)

*Local density of states at $E=-0.05\,t$ of the same ribbon, repeated three
times along $x$. Left: the weight on each site. Right: the total density of
states in the energy window.*

The weight is large on the two outer edges, the chiral edge states of each
half. In the middle of the ribbon a second line of weight appears, the
domain wall states. They are more spread out than the edge states. The
reason for this is that they decay into the bulk on both sides, over a
length set by the gap, and a Haldane hopping of $0.1$ gives a small gap.
This is what an STM map at a bias inside the gap would show.

## What to watch for

- On the Chain lattice every site has $y=0$, so the whole system takes the
  values of Part 1 and the other parts do nothing.
- Haldane, Anti-Haldane and Kane-Mele are shown only on the two honeycomb
  ribbons, since they need the second-neighbor chirality of the honeycomb
  lattice. Sublattice imbalance and Antiferromagnetism are shown only on the
  honeycomb and Lieb ribbons, the lattices with two sublattices. The same
  rule hides them in every part tab, including the tabs of parts 3 to 6.
- Exchange field, Rashba, Kane-Mele and Antiferromagnetism are shown only
  for a spinful or Nambu Hamiltonian, and swave pairing only for Nambu, see
  [Spinless, spinful and Nambu](../hamiltonian-type.md).
- There is no orbital magnetic field on this page, since a field that
  changes from part to part needs its own gauge.
- A part must be wider than the decay length of the states you look at.
  With a small gap the states of the two boundaries of a part overlap and
  hybridize, and the in-gap bands split. Increase Width before you trust a
  gap in the edge spectrum.
- A state at a boundary near the middle of the ribbon has $y\approx 0$.
  Colored by the $y$ position, it has the same color as a bulk state, so
  use the LDOS for those states.
- The DOS uses $5\,W/\delta$ energies for an energy window $W$ and a
  smearing $\delta$, so a small smearing makes it slow. ED and KPM sum over
  the k-points, while the Green function mode integrates adaptively and
  ignores Number of k-points.
