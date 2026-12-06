# Spinless, spinful and Nambu

In this page we will see how the **Hamiltonian type** fixes the Hilbert
space of the calculation. Together with the lattice, it decides which terms
and menu items the page offers.

## Three Hilbert spaces

The question is how many degrees of freedom each site carries. The
**Hamiltonian type** menu sits at the bottom of the "Terms in the
Hamiltonian" panel, just above the mean-field switch. It exists in the modes
with self-consistent mean field: Islands, Ribbons, Sheets, 3D crystals,
Films, Multilayer graphene, Hybrid ribbons and Hybrid films.

![The Single particle terms of the Sheets mode, with the Hamiltonian type menu at the bottom](img/general/wf_single_particle.png)

*The single-particle terms of the Sheets mode for a spinful honeycomb lattice, with the Hamiltonian type menu at the bottom.*

- **Spinless**: one orbital per site, so the Hamiltonian of $N$ sites is an
  $N\times N$ matrix. This is enough for orbital physics, such as the
  Haldane model or a charge density wave, and it is the cheapest choice.
- **Spinful**: each site carries the electron spin, so the matrix is
  $2N\times 2N$. This is the default. Magnetism and spin-orbit coupling need the spin, so
  they exist for Spinful and Nambu, and not for Spinless.
- **Nambu**: the spinful space is doubled again with an electron and a hole
  sector, the Bogoliubov-de Gennes form, so the matrix is $4N\times 4N$. This
  is what we need for superconducting pairing, and each eigenvalue appears
  twice, at $+E$ and at $-E$.

As a result, a model without spin terms shows each band once as Spinless
and twice as Spinful, since the two spins are degenerate. As Nambu it shows
each band four times, two of them mirrored around zero energy.

## Which terms each type offers

The orbital terms are offered for every type: the hoppings, the Fermi
energy, the sublattice imbalance, Haldane and Anti-Haldane, and the V1 and
V2 mean-field interactions. The same holds for the terms that some modes
add, such as the crystal field, the Peierls and in-plane magnetic fields
and the strain. The other terms need more structure.

- **Need spin** (shown for Spinful and Nambu, hidden for Spinless): the
  exchange field, Rashba, Kane-Mele, Anti Kane-Mele, the antiferromagnetic
  term, the Hubbard U, and the J1, J2 and J3 exchange interactions. Note that
  U couples the up and down densities on one site, so it has no meaning
  without spin.
- **Need Nambu** (shown only for Nambu): the s-wave and p-wave pairing.
  Pairing mixes electrons and holes, so it has no meaning without the
  doubled space.

For Spinless the buttons whose result is a spin quantity are disabled too:
the magnetization and the two inelastic tunneling (IETS) calculations.

## The lattice rules

The lattice adds a second set of rules, see [Geometry](geometry.md).

- **Honeycomb-derived lattice** (honeycomb in any cell, multilayer and
  twisted graphene, hyperhoneycomb): Haldane, Anti-Haldane, Kane-Mele and
  Anti Kane-Mele. These terms are built from the chirality of the
  second-neighbor paths of the honeycomb lattice.
- **Lattice with sublattices** (the honeycomb family, Lieb, Diamond and the
  two-site chain): the sublattice imbalance and the antiferromagnetic term.
  Both give opposite signs to the two sublattices, so they need a lattice
  where the two are defined. Kagome and Pyrochlore are not in this group.

A term that is restricted both ways, such as Kane-Mele, is shown only when
the lattice and the Hamiltonian type both allow it. A hidden term is left
out of the [pyqula code](pyqula-code.md). A term hidden by the Hamiltonian
type, and a hidden sublattice imbalance or antiferromagnetic term, is off, and
a value it held before is ignored by every calculation. Note that this is not
the case for Haldane, Anti-Haldane, Kane-Mele and Anti Kane-Mele. A value typed
on a honeycomb lattice stays in its hidden field, and on Kagome and Lieb the
Islands, Ribbons, Sheets, Huge islands and the two embedding modes still add
it to the Hamiltonian. Set these fields to zero before switching away from
honeycomb. When a term is shown again, its old value comes back and is active
again.

## The operator and initial guess menus

The menus that pick an operator, to color the bands, project the density of
states, weight a Fermi surface or a Chern number, follow the same rules. So
do the parameter menu of a sweep and the initial guess of the
[self-consistent mean field](scf.md). Each item is offered only when it
means something.

- **Sx, Sy, Sz**: need spin, so Spinful or Nambu.
- **hole**: the projector on the hole sector, needs Nambu.
- **valley**: needs a honeycomb-derived lattice.
- **sublattice**: needs a lattice with sublattices.
- **Berry, valleyberry**: the Berry curvature operators, only for
  two-dimensional systems.
- **Bulk, Surface**: separate the sites by where they sit in the system.
  The criterion is the distance to the center in an island, $y$ in a ribbon
  and $z$ in a film. So they need the system to extend in that direction.
  The bulk keeps the sites near the middle of that extent, so it is empty
  with only two rows or two layers: Surface needs at least two distinct
  positions across the system, and Bulk at least three. As a result both
  are offered for islands, ribbons three rows wide or more, films and
  multilayer graphene with three layers or more. A ribbon two rows wide,
  bilayer graphene and the Heavy fermion lattice, whose two kinds of
  electrons sit on two layers, offer Surface only. Neither is offered for
  a chain, a film one layer thick, a flat sheet or a 3D crystal.

The density of states has one more rule, because its Mode decides which
operators it can project on.

- **Green**: the Green's function method exists only for ribbons and
  sheets, so islands and 3D crystals do not offer it. It needs an operator
  that does not depend on the momentum, so valley, Berry, valleyberry and
  IPR are not offered with it.
- **KPM**: the kernel polynomial method projects only on a projector, an
  operator whose square is itself. So with KPM the operator menu offers
  None, electron, hole, Bulk and Surface, and Bulk and Surface only for a
  spinful or Nambu Hamiltonian.

When we go back to ED, the operator we picked before comes back.

A choice you made comes back selected as soon as it is offered again, for
example after going to Spinless and back to Spinful.

The modes without the Hamiltonian type menu filter their menus by what their
Hamiltonian always is. Twisted multilayer graphene is spinless, so it never
offers the spin operators. Transition metal dichalcogenides offer the hole
projector once the s-wave pairing is set.
