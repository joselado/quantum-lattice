# Twisted multilayer graphene

In this page we will see the mode for twisted graphene multilayers, where a
small rotation between layers creates a moiré pattern and narrow bands.

## What this mode models

The system is a stack of graphene layers in which some layers are rotated
with respect to the others. The rotation creates a moiré pattern, a
superlattice with a period much larger than the carbon-carbon distance, and
the electrons feel it as a slowly varying interlayer coupling. The question
this mode answers is how the twist angle, the stacking and a displacement
field change the low-energy moiré bands, and where in the moiré cell those
states live. This is what STM measures as a modulation of the local density
of states with the moiré period, and what transport sees as the correlated
states of the flat-band regime.

![Twisted multilayer graphene page](../img/tbg/page.png)

*The page with the Hamiltonian at the top left, the Geometry tab at the bottom
left and the Bands tab open on the right.*

## Setting up the system

The geometry is chosen with three controls of the Geometry tab.

- **Cell size**: an integer $n$ that fixes a commensurate twist angle, and
  with it the size of the moiré unit cell. A larger $n$ gives a smaller angle
  and a bigger cell. For the twisted bilayer, $n=3$ gives $9.4^\circ$ with
  $148$ atoms, $n=5$ gives $6.0^\circ$ with $364$ atoms, and the default
  $n=7$ gives $4.4^\circ$ with $676$ atoms. The number of atoms grows roughly
  as $n^2$, so the angle you can reach is limited by the cost.
- **Multilayer type**: which stack is built.
    - Twisted bilayer: two layers with a relative twist.
    - Aligned bilayer AA, aligned bilayer AB and aligned trilayer ABC: the
      untwisted stacks, built in the same large cell, as a reference to
      compare with the twisted ones.
    - Twisted trilayer 010: the middle layer rotated, the outer two aligned.
    - Twisted trilayer 001: the first two layers aligned and the third one
      rotated.
    - Twisted tetralayer 0101: four layers with alternating rotation.
    - Twisted bi-bilayer AB AB and AB BA: two Bernal bilayers with a twist
      between them, in the two relative orientations.
    - Twisted bi-trilayer ABC: two rhombohedral trilayers with a twist
      between them.
- **Relax structure**: off by default. When on, the atoms are first relaxed in
  the plane, balancing the interlayer stacking energy against the elastic
  energy of each layer. As a result the AA regions shrink and the AB and BA
  domains grow, as they do in a real twisted bilayer. The relaxation runs
  once per cell size and multilayer type, and is reused afterwards.

The Hamiltonian is always spinless, so this page has no Hamiltonian type
selector and no spin terms. Its terms are:

- **Interlayer**: the interlayer hopping $t_\perp$, in units of the in-plane
  hopping $t$, decaying exponentially with the distance between the two sites.
  Note that it also carries a factor $(d_z/r)^2$, with $d_z$ the vertical and $r$
  the full distance between the sites, which the formula next to the field does
  not show. So the hopping between sites that are not on top of each other is
  smaller than the formula gives.
  Together with the twist angle it sets the width of the moiré bands. In
  principle, a larger interlayer hopping moves the flat-band regime to larger
  angles, since what matters is roughly the ratio of the interlayer hopping to
  the kinetic energy at the moiré scale.
- **Electric bias**: an onsite energy $V_b z$ proportional to the height $z$,
  meaning a perpendicular displacement field between the layers. Neighboring
  layers are $3$ apart in units of the carbon-carbon distance, so their onsite
  energies differ by $3V_b$.
- **Fermi energy** and **Crystal field**: see
  [Hamiltonian terms](../reference/terms.md).
- **In-plane B field** and its angle: the field is shown but cannot be edited
  on this page, so it stays at zero.
- **Measure with respect to half filling**: when checked, the Fermi energy is
  placed at half filling before every calculation, computed on a coarse
  k-mesh, and the Fermi energy field then has no effect. When not checked,
  zero energy is only roughly at charge neutrality, so a Dirac point can sit
  slightly away from zero.

This mode has no mean-field interactions. Atoms can be removed in the Modify
geometry tab, as described in [Geometry](../geometry.md).

## Calculation buttons

Every button is described in [Calculation buttons](../reference/buttons.md).
The tabs of this mode are:

- **Structure**: the moiré cell seen from above, a 3D view, and a
  side-by-side view of the rigid and the relaxed structure. This last view
  colors the relaxed structure by the local displacement, and it runs the
  relaxation if needed, regardless of the Relax structure switch, so it is a
  preview before you turn relaxation on.
- **Bands**: the band structure along $\Gamma$, $K$, $M$, $K'$ of the moiré
  Brillouin zone. Only the **Number of bands** states closest to zero energy
  are computed, which keeps the cost low for a large cell. A value of 0
  computes all of them. The bands can be
  colored by an operator: valley, sublattice, Berry curvature, inverse
  participation ratio, position, and the bulk and surface projectors, which
  separate the sites by their height.
- **Single LDOS**: the local density of states at one energy, shown as a map
  over a few moiré cells.
- **LDOS**: the local density of states at several energies. At each k-point it
  computes the **Number of waves** states closest to zero energy, and adds more
  until the energy window is covered. As a result this field changes the cost
  and not the result, and it is fastest when it covers the window from the
  start.
- **DOS**: the density of states, in two modes. "Lowest" keeps only the
  **Number of waves** eigenvalues closest to zero energy, so it is cheap and
  correct only around zero. "KPM" uses the kernel polynomial method over the
  whole spectrum. Note that the KPM mode broadens every peak by five times
  the Smearing field, while the Lowest mode uses the Smearing as it is.
- **FS**: the Fermi surface in the moiré Brillouin zone.
- **DOS Bands**: the band structure smeared into a k-resolved density of
  states.
- **Site DOS**: click a site to get its local density of states, always with
  the kernel polynomial method, since the moiré cell is too large for exact
  diagonalization.

## Result plots

Let us start with the bands of the twisted bilayer. For a calculation that
stays short we use cell size $5$, meaning a twist angle of
$6.0^\circ$ and $364$ atoms, with $40$ k-points and $20$ bands. All the
other fields keep their defaults, so the interlayer hopping is $0.4$.

![Twisted bilayer bands at 6 degrees](../img/tbg/bands_n5.png)

*Bands of the twisted bilayer at cell size 5 (6.0 degrees), 40 k-points and
20 bands.*

The two bands closest to zero energy touch at $K$ and $K'$ of the moiré
Brillouin zone. These are the Dirac cones of the two layers, folded into the
small moiré zone, with a velocity smaller than in a single layer. Between
$K$ and $K'$ they bend into a saddle point at $M$, at roughly $\pm 0.05t$,
which gives a van Hove singularity in the DOS. Going to larger cell sizes,
meaning smaller angles, these two bands become narrower, and this is the
road to the flat-band regime.

We can check this van Hove singularity in the DOS tab, the quantity that
tunneling spectroscopy measures. We keep cell size $5$ and take mode Lowest,
$400$ k-points, meaning a $20\times 20$ mesh, $20$ waves and smearing
$0.015$.

![DOS of the twisted bilayer at 6 degrees](../img/tbg/dos_n5.png)

*DOS of the twisted bilayer at cell size 5, Lowest mode with 20 waves, 400
k-points and smearing 0.015.*

Close to zero energy the DOS has a dip, the Dirac points at $K$ and $K'$,
between two peaks at roughly $\pm 0.045t$, which are the van Hove
singularities of the saddle points at $M$. The two peaks have different
heights, since the interlayer hopping breaks the symmetry between electrons
and holes. For the same reason zero energy is only roughly at charge
neutrality. Beyond
$\pm 0.5t$ the DOS drops to zero, but this is not a gap: only the $20$
eigenvalues closest to zero are computed at each k-point. In the bands plot
above these $20$ states run out at roughly $|E|=0.4t$ close to $K$, so the
DOS can be trusted only for $|E|$ below roughly $0.3t$, and the large peaks
around $\pm 0.4t$ are already cut.

Now we ask where the states of the van Hove singularity live. In the Single
LDOS tab we take energy $0.05$, smearing $0.02$, $9$ k-points, meaning a
$3\times 3$ mesh, and supercell $3$, again at cell size $5$.

![LDOS of the twisted bilayer at the van Hove energy](../img/tbg/ldos_n5.png)

*Local density of states at energy 0.05 for cell size 5, over 3 by 3 moiré
cells.*

The weight is concentrated in bright spots that form a triangular lattice
with the moiré period. These spots are the AA regions, where the two layers
sit on top of each other. This is the localization of the low-energy moiré
states on the AA regions, and it is what STM sees as bright spots in a twisted
bilayer.

## What to watch for

- The cost is set by the cell size. For a first look use a small cell size,
  then increase it once the settings are right. The DOS in KPM mode and the
  Site DOS remain usable for large cells, while the Bands, the Single LDOS,
  the LDOS and the DOS in Lowest mode compute only a few states around zero
  energy.
- In Lowest mode the DOS is meaningful only close to zero energy. To see more
  of the spectrum, increase the number of waves, which costs more.
- In the Single LDOS and the DOS tabs the number of k-points is the total
  number of points of the mesh, and its square root, rounded, is taken per
  direction. So $9$ and $10$ both give a $3\times 3$ mesh, and the default
  $100$ of the DOS tab gives $10\times 10$. A coarse mesh is in practice
  enough for a large moiré cell, since its Brillouin zone is small.
- The Bands, LDOS, DOS and FS tabs follow the Parallel execution switch of
  the sidebar, described in [Running a calculation](../running.md), and for
  a large cell this is where it pays off.
- The relaxation can take a while for a large cell, the first time it is
  needed. It is not repeated
  when you change the interlayer hopping or the bias, only when you change
  the cell size or the multilayer type.
- The Hamiltonian is spinless and honeycomb, so the spin operators are never
  offered. The valley, Berry curvature and valley Berry curvature operators
  always are.
