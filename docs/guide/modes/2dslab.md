# Films

In this page we will see the Films mode, a slab of finite thickness cut from a
three-dimensional crystal. The film is periodic in the plane and has two surfaces, a top and a
bottom one. The question it answers is how the bulk bands of the crystal become the subbands
of a thin film, and which states live at its surfaces, as ARPES and STM see them on a real
film.

## Setting up the film

The Geometry tab has three fields. The type of lattice picks the crystal, the thickness is the
number of unit cells stacked along the normal of the film, and the supercell repeats the
in-plane cell $n \times n$ times. The film plane is the plane of the first two lattice vectors
of the crystal:

- Diamond: two sites per cell, a (111) film with a hexagonal Brillouin zone.
- Cubic: one site per cell, a (001) film with a square Brillouin zone.
- Pyrochlore: four sites per cell, a (111) film of alternating kagome and triangular layers.
- Hyperhoneycomb: four sites per cell, a film with a rectangular in-plane cell.

The number of sites is the thickness times the sites per cell, so the default thickness of 10
gives 20 sites for Diamond and 40 for Pyrochlore. A thin film is the cheap limit, and the
bulk limit needs a thickness larger than the decay length of the surface states.

![The Geometry tab of the Films mode](../img/2dslab/geometry-tab.png)

*The Films mode with the Diamond lattice: the film fields on the right, the terms of the film
on the left.*

Most terms are the shared ones, see [Hamiltonian terms](../reference/terms.md). Four are
specific to a film:

- Strain multiplies the hopping $t$ of the first-neighbor bonds along the normal of the film by
  $1+\varepsilon$, a uniaxial strain along $z$. It acts on the Cubic, Diamond and Hyperhoneycomb
  films. The Pyrochlore film has no bond along its normal, so there the strain does nothing.
- Crystal field is an onsite energy computed from the geometry itself, from the number of
  neighbors each site has around it. In a film it shifts the surface layers with respect to
  the bulk ones, like a surface potential. Its magnitude sets the spread of the onsite
  energies, and its sign sets the direction: a positive value puts the surface sites, which
  have fewer neighbors, below the bulk ones, and a negative value puts them above.
- In-plane B field is an orbital magnetic field $B$ parallel to the film. It enters as a
  Peierls phase $e^{i 2\pi B z (\Delta x \sin\pi\phi - \Delta y \cos\pi\phi)}$ on each
  hopping, where $z$ is the height of the center of the bond and $\Delta x$, $\Delta y$ its
  in-plane components, meaning that the phase grows with the height in the film. $B$ is in
  flux quanta per unit area. A film with all its sites at one height feels no in-plane field.
- In-plane B field angle is the direction $\phi$ of that field in the plane, in units of
  $\pi$, so 0.5 turns the field by 90 degrees.

As in the other modes, the page shows only the terms that make sense for the lattice and the
[Hamiltonian type](../hamiltonian-type.md). Kane-Mele appears for Diamond, where it gives the
Fu-Kane-Mele topological insulator, and for Hyperhoneycomb. Haldane and the "anti" versions give
nothing on these lattices, so this page does not have them. The sublattice imbalance and the antiferromagnetism appear for
Diamond and Hyperhoneycomb. The spin terms are hidden for a spinless Hamiltonian, and the
s-wave pairing appears only for Nambu.

## Calculations

The buttons are described in [Calculation buttons](../reference/buttons.md); here we list
what each one gives for a film.

- Structure: the film seen from above, or in a 3D view where the two surfaces are visible.
- Bands: the subbands along the k-path of the in-plane Brillouin zone. Colored by
  z-position, each state gets its mean height in the film, so a state on the top surface is
  red, one on the bottom surface blue, and a bulk state black.
- DOS Bands: the spectral function along the same path, what ARPES measures.
- DOS: the density of states of the film, by exact diagonalization, Green's functions or the
  kernel polynomial method. With the Bulk or Surface operator it is projected on the inner
  or the outer layers of the film, so the surface contribution can be read apart from the
  bulk one.
- LDOS: a map of the local density of states against energy and site index, described below.
- FS: the Fermi surface of the film.
- Topology 2D: the Chern number, the $Z_2$ invariant and the Berry curvature of the film as a
  two-dimensional system.
- SDOS: the momentum-resolved spectral function at the edge of a semi-infinite film, next to
  the bulk one.
- Magnetism: the magnetic moment of each site as arrows,
  $\mathbf m(\mathbf r)=\sum_n\langle\Psi_n\rvert\boldsymbol{\sigma}_{\mathbf r}\lvert\Psi_n\rangle$
  summed over the occupied states, so a fully polarized electron gives 1. After an SCF it is
  the moment of the self-consistent state, and with only an applied exchange field it is the
  spin polarization this field induces.
- Site DOS: click a site to get the density of states on that site.

The film has an SCF with the onsite and neighbor interactions of
[Self-consistent mean field](../scf.md). Unlike the Sheets mode, its Convergence tab has no
tolerance field. The smearing of that tab is the temperature of the occupations in the
mean-field loop, and the SCF does not name the order it finds.

## A worked example: surface states of a diamond film

Let us see how a film separates surface and bulk states. A (111) film of the diamond lattice
with first-neighbor hopping has a flat band of surface states at zero energy on each surface,
the three-dimensional analog of the zigzag edge states of graphene. The top surface ends on
one sublattice and the bottom surface on the other. A sublattice imbalance $m$ is a potential
$+m$ on one sublattice and $-m$ on the other, so it moves the two surface bands apart, to $+m$
and $-m$.

For concreteness we take the Diamond lattice, a thickness of 10, a Spinless Hamiltonian and a
sublattice imbalance of 0.3. The Bands tab with the operator set to z-position and 100 k-points
gives

![Bands of a diamond film colored by the z-position](../img/2dslab/diamond-film-bands-z.png)

*Subbands of a Diamond film of thickness 10, sublattice imbalance 0.3, colored by the height
of each state in the film.*

The black continuum is the bulk, quantized in the film into many subbands. Inside the gap
between $K$ and $K'$ there are two flat bands at $E=\pm 0.3$, one red and one blue, so each
one lives on a single surface. They exist only in the part of the Brillouin zone around $M$,
which is the projection of the region where a surface state of this lattice survives. The LDOS
tab, with an energy window of 1.0, 200 energies and 20 k-points, gives the same information
in real space:

![Local density of states of a diamond film against energy and depth](../img/2dslab/diamond-film-ldos.png)

*Local density of states of the same film against energy and site index, from the top
surface (0) to the bottom one (19).*

The vertical axis is labelled z-position, but it is the index of the site in the film. Index 0
is the top surface and the last index the bottom one, so the axis runs opposite to the height.
The bulk states fill the whole thickness for $|E|$ above roughly 0.45. The bright spot at
$E=+0.3$ sits at index 0, the top surface, like the red band of the bands plot, and the one at
$E=-0.3$ sits at the bottom surface. This is what an STM tip sees on each face of the film: a
sharp peak in $dI/dV$ at the energy of the surface band. Both plots take a few seconds.

## What to watch for

- The cost grows with the cube of the number of sites in the cell, which is the thickness
  times the sites per cell times the square of the supercell. Keep the supercell at one unless
  an in-plane order needs it, and grow the thickness only until the surface states stop
  changing.
- In a thin film the two surfaces overlap and the surface states hybridize, which opens a gap
  that is a finite-size effect and not a property of the surface.
- The Bulk and Surface operators of the DOS tab are hidden when the film has no extent
  along $z$, a single layer of a lattice with one site per cell along the normal.
- The LDOS map is computed on a k-mesh with its number of k-points per direction, 20 by
  default. A flat surface band that covers only part of the Brillouin zone needs a mesh fine
  enough to sample that part.

For the shared workflow see [Geometry](../geometry.md), [Running a calculation](../running.md)
and [Saving your work](../saving.md).
