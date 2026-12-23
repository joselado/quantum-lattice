# Multilayer graphene

In this page we will see the mode for stacks of one to four graphene layers,
and how the stacking order changes the low-energy electronic structure.

## What this mode models

The system is a stack of honeycomb layers along $z$, coupled by an interlayer
hopping. The question it answers is how the stacking sequence, a
perpendicular electric field and the usual single-particle and interacting
terms shape the bands near the Dirac points. A single layer has Dirac cones, an AB
bilayer has quadratic bands touching at $K$, and an ABC trilayer has an even flatter
band touching, so the density of states near charge neutrality grows with the
number of rhombohedral layers. This is what transport and ARPES see when the
stacking or the displacement field is changed.

![Multilayer graphene page](../img/multilayergraphene/page.png)

*The page with the Hamiltonian terms on the left, the Geometry tab at the
bottom right and the calculation tabs at the top right.*

## Setting up the system

The geometry is chosen with two fields of the Geometry tab.

- **Stacking**: a code with one letter per layer, from one to four layers.
  Each letter is the in-plane position of that layer: A, B and C are the
  three positions of the honeycomb lattice, so "AB" is the Bernal bilayer,
  "ABA" the Bernal trilayer, "ABC" the rhombohedral trilayer and "AA" the
  aligned bilayer. Every code starts with A, since a global shift changes
  nothing.
- **Supercell**: how many times the unit cell is repeated in the plane. It
  stays at 1 unless you want to remove atoms or host a real-space pattern.

Atoms are removed in the Modify geometry tab, as described in
[Geometry](../geometry.md). Note that in this mode "Remove single bonds" is
on by default, which changes nothing for a complete stack but does act after
you remove atoms by hand.

The lattice is always honeycomb, whatever the stacking. So the Haldane,
Kane-Mele, anti-Haldane, anti-Kane-Mele, sublattice imbalance and
antiferromagnetism terms are always offered, and the valley and sublattice
operators too. The Hamiltonian type (see
[Spinless, spinful and Nambu](../hamiltonian-type.md)) decides the rest: the
exchange field, Rashba, Kane-Mele, anti-Kane-Mele and antiferromagnetism need
spin, and the s-wave pairing appears only for Nambu.

Two terms are specific to stacks.

- **Interlayer hopping** $t_\perp$: the hopping between two sites of
  neighboring layers that sit exactly on top of each other, the dimer sites,
  in units of the in-plane hopping $t$. Its formula is
  $t_\perp\sum c^\dagger_i c_j$ over the vertically stacked pairs $ij$,
  meaning that $t_\perp$ is the dimer coupling $\gamma_1$ of a Bernal or
  rhombohedral stack. Sites that are not vertically aligned are not coupled,
  so there are no skew hoppings $\gamma_3$ and $\gamma_4$. The default
  is $0.3$. It sets the splitting between bonding and antibonding layer
  combinations, so it sets the energy scale of every stacking effect.
- **Interlayer bias**: an onsite energy $V_b z$ proportional to the height $z$
  of the site, meaning a perpendicular electric field. Neighboring layers are
  $3$ apart in units of the carbon-carbon distance, so their onsite energies
  differ by $3V_b$. It breaks the symmetry
  between the top and the bottom layer, and in AB and ABC stacks it opens a
  gap at charge neutrality, the gap measured in dual-gated transport.

The other terms (crystal field, exchange field, in-plane magnetic field and
the topological terms) are described in
[Hamiltonian terms](../reference/terms.md).

This mode has interactions. The Many-body interactions sub-tab holds the
density-density couplings U, V1 and V2 and the spin-spin couplings J1, J2 and
J3, and the mean field is solved as described
in [Self-consistent mean field](../scf.md). U and the spin-spin couplings
appear only for a Hamiltonian with spin.

## Calculation buttons

Every button is described in [Calculation buttons](../reference/buttons.md).
The tabs of this mode are:

- **Structure**: the stack seen from above, colored by height, and a 3D view.
- **Bands**: the band structure along a path through $\Gamma$, $K$, $M$ and
  $K'$, optionally colored by an operator. The "zposition" operator colors
  each state by its average height, which tells you which layer it lives on.
- **DOS Bands**: the band structure smeared into a k-resolved density of
  states, useful for a large supercell.
- **DOS**: the density of states, by exact diagonalization on a k-mesh (ED),
  a Green's function (Green) or the kernel polynomial method (KPM), optionally
  projected on an operator.
- **LDOS**: the local density of states on every site, at a set of energies.
- **FS**: the Fermi surface, the constant-energy contours in the Brillouin
  zone.
- **Topology 2D**: the Chern number, the $Z_2$ invariant and the Berry
  curvature in the full zone or along a path.
- **SDOS**: the k-resolved density of states at the edge of the stack, made
  semi-infinite along one in-plane direction, so that edge states show up as
  lines inside the bulk gap.
- **Magnetism**: the magnetic moment of every site,
  $\mathbf m(\mathbf r)=\sum_n\langle\Psi_n\rvert\boldsymbol{\sigma}_{\mathbf r}\lvert\Psi_n\rangle$
  summed over the occupied states, so a fully polarized electron gives 1. It
  needs a Hamiltonian with spin. After a magnetic mean-field solution it is
  the moment of the self-consistent state, and with only an applied exchange
  field it is the spin polarization this field induces.
- **Sweep**: repeats a calculation (gap, DOS, Chern number or eigenvalues)
  while one term changes over a range.
- **Site DOS**: click a site to get its local density of states.

## Result plots

As a first example, let us look at how a displacement field acts on a
rhombohedral trilayer. We take stacking "ABC", Hamiltonian type Spinless,
interlayer bias $0.1$ and the operator "zposition" in the Bands tab, with
$300$ k-points. All the other fields keep their defaults.

![ABC trilayer bands colored by height](../img/multilayergraphene/bands_abc_bias.png)

*Bands of the ABC trilayer with interlayer bias 0.1, colored by the height of
each state.*

The outer layers sit at $z=\pm 3$ in the units of the colorbar, so the bias
shifts their onsite energies by $0.3$ in magnitude, in opposite directions.
Along the whole path the three bands of each sign carry distinct colors, red
and blue for the two outer layers and black in between, which is the middle
layer or an equal weight on both outer layers. What matters is what happens
close to $K$ and $K'$: the two bands nearest to zero energy are red and blue,
meaning that the low-energy states live on the outer layers. This is the
characteristic property of rhombohedral stacks, and as a result the bias
acts on these states directly and opens a gap. On this scale the gap is
small, so to see it you can zoom the energy axis of the plot window.

The gap is clearer in the density of states, and this is what tunneling
spectroscopy and transport measure. We keep stacking "ABC" and Hamiltonian
type Spinless, and in the DOS tab we take mode ED, $150$ k-points per
direction, energy window $0.5$ and smearing $0.01$. We compute it twice,
with interlayer bias $0$ and $0.1$.

![ABC trilayer DOS without bias](../img/multilayergraphene/dos_abc_nobias.png)

*DOS of the ABC trilayer without bias, ED with 150 k-points per direction and
smearing 0.01.*

![ABC trilayer DOS with bias](../img/multilayergraphene/dos_abc_bias.png)

*The same calculation with interlayer bias 0.1.*

Without bias the DOS stays finite at zero energy, with a small peak, since
the low-energy bands of the ABC trilayer are very flat around $K$. With bias
$0.1$ a gap of roughly $0.2t$ opens around zero energy, and the weight moves
into two sharp peaks at its edges. These peaks come from the bands that bend
back near $K$, a shape often called a Mexican hat, which gives a van Hove
singularity at the band edge. The DOS inside the gap does not go exactly to
zero because of the smearing. The small wiggles away from zero come from the
k-mesh, and they go down with more k-points.

As a further example, we compute the density of states of the Bernal
trilayer. We take stacking "ABA", Hamiltonian type Spinless, DOS mode ED,
$100$ k-points per direction, smearing $0.03$ and energy window $1.5$.

![ABA trilayer DOS](../img/multilayergraphene/dos_aba.png)

*Density of states of the ABA trilayer, ED with 100 k-points per direction and
smearing 0.03.*

The DOS has a minimum at zero energy, but it does not vanish as it would for a
single layer. The reason for this is that the ABA trilayer is, in practice, a
monolayer-like Dirac cone plus a bilayer-like pair of quadratic bands, and the
quadratic bands give a finite DOS at charge neutrality. The peaks near
$\pm t$ are the van Hove singularities of the $M$ point, split by the
interlayer hopping.
With a smearing of $0.03$ and $100$ k-points the small wiggles on the peaks
come from the k-mesh, and they go away with more k-points.

## What to watch for

- The cost grows with the number of layers and the supercell, but a stack
  of four layers in its primitive cell is still cheap. The expensive buttons
  are the sweep, which repeats a calculation many times (and solves the
  mean field at each value when it is switched on), and a
  self-consistent calculation on a large supercell.
- The interlayer bias acts per unit height, so the same value gives a larger
  potential difference in a thicker stack.
- With stacking "A" the system is a single layer, so the interlayer hopping
  and the interlayer bias do nothing. The Bulk and Surface operators, which
  separate the sites by their height, are offered in the Bands and DOS
  operator menus only for two or more layers, since a single layer has no
  extent in $z$.
- The spin operators Sx, Sy and Sz are offered only for a spinful or Nambu
  Hamiltonian, since a spinless one has no spin to measure. The valley and
  sublattice operators are always offered, since every stacking is built
  from honeycomb layers.
- The sweep offers the sublattice imbalance, the three components Jx, Jy
  and Jz of the exchange field, Rashba, Haldane, Kane-Mele, the
  antiferromagnetism, the Fermi energy, s-wave pairing and anti-Haldane, as
  in Sheets. A parameter appears only when its term field is shown, so the
  exchange components, Rashba, Kane-Mele and the antiferromagnetism need
  Spinful or Nambu, and s-wave pairing needs Nambu.
