# A first calculation

In this page we will now see the typical workflow of Quantum Lattice on the
simplest topological example, the Haldane model on the honeycomb lattice. We
compute the band structure of graphene, we open a gap with a Haldane term, and
we check that the gap is topological with the Chern number. Most modes work
in the same way, so what we do here carries over to the rest of the
application. The plots of this page were made with **Dark plots** switched
off, see [The window](interface.md), so they come out in the light style.

## The workflow in short

Almost every calculation has five steps.

1. Pick a mode in the sidebar, here **Sheets**, the mode for bulk 2D lattices.
2. On the **Geometry** tab, choose the lattice and its size.
3. On the **Terms in the Hamiltonian** tab, set the parameters of the
   Hamiltonian. In modes with interactions, such as Sheets, the
   single-particle terms are on its **Single particle** sub-tab. A term left
   at `0.0` is simply absent, so we only touch the fields we care about. A
   field set away from zero is shown in bold, so we see at a glance which
   terms are active.
4. Open a calculation tab, for instance **Bands**, and press its button. The
   result opens in its own plot window, and the main window stays responsive.
5. Change a parameter and press the button again. An open plot is never
   updated afterwards, a change only affects the next calculation.

If we are interested in interaction-driven physics, such as magnetism or
charge order, we switch on the mean field before step 4, as explained in
[Self-consistent mean field](scf.md). To keep a result, we use **Save
results**, see [Saving your work](saving.md).

![The Sheets mode](img/general/start_window_2d.png)

*The Sheets page: the Hamiltonian terms on the left, the calculation tabs on
the top right, the Geometry and Modify geometry tabs on the bottom right.*

## The band structure of graphene

The simplest model of graphene is a first-neighbor tight-binding model on the
honeycomb lattice,

$$
H = t\sum_{\langle ij \rangle} c^\dagger_i c_j ,
$$

where $t$ is the hopping between neighboring sites. The lattice has two
sublattices, A and B, and the hopping only connects A with B. As a result the
two bands touch linearly at the two valleys $K$ and $K'$, the Dirac points,
and this is what ARPES sees in graphene.

To compute it, we open **Sheets** and keep the default lattice, Honeycomb,
with a supercell of 1 on the **Geometry** tab.

![The Geometry tab](img/general/start_2d_geometry_tab.png)

*The Geometry tab of Sheets, with the type of lattice and the supercell.*

On the **Single particle** sub-tab of **Terms in the Hamiltonian** we keep
**Hoppings** at 1.0, so all energies are in units of the hopping $t$. We set
**Hamiltonian type**, below the terms, to Spinless, since its
default is Spinful. The spin plays no role here, and a spinless Hamiltonian
is half the size. On the **Bands** tab we set **Operator** to sublattice and
**Number of k-points** to 200, instead of the default 500, and press **Band
structure**.

![The Bands tab](img/general/start_2d_bands_tab.png)

*The Bands tab with its default values: the operator that colors the bands,
the number of k-points along the path, and the button.*

![Bands of graphene](img/general/start_bands_pristine.png)

*Bands of the honeycomb lattice, spinless, hopping 1.0, colored by the
sublattice operator, 200 k-points.*

The plot shows the energies along the path $\Gamma$, $K$, $M$, $K'$, $\Gamma$,
with the occupied states shaded. The two bands touch at $K$ and $K'$ at zero
energy, the Dirac points, and the bandwidth goes from $-3t$ to $3t$. The
color is the expectation value of the sublattice operator, $+1$ for a state
fully on A and $-1$ for a state fully on B. Here it is exactly zero
everywhere, meaning that every eigenstate lives equally on the two
sublattices, which is what we expect when nothing distinguishes A from B.

## Opening a gap with the Haldane term

The Haldane term is a complex second-neighbor hopping,

$$
H_H = i t_H \sum_{\langle\langle ij \rangle\rangle} \nu_{ij}\, c^\dagger_i c_j ,
$$

where $\nu_{ij}=\pm\sqrt{3}/2$ depends on whether the path from $j$ to $i$ turns left
or right. The magnitude $\sqrt{3}/2$ is pyqula's convention, the sine of the angle between
the two bonds of the path, so the **Haldane** field is $2/\sqrt{3}$ times the usual $t_2$
with $\nu_{ij}=\pm 1$. You can think of it as a staggered magnetic flux inside the
hexagon, with zero net flux through the unit cell. It breaks time-reversal
symmetry, and it gives a mass of opposite sign at the two valleys, proportional
to $t_H$.

We set **Haldane** to 0.1 on the **Terms in the Hamiltonian** tab, keep
everything else, and press **Band structure** again.

![Bands of the Haldane model](img/general/start_bands_haldane.png)

*Bands of the honeycomb lattice with Haldane 0.1, spinless, colored by the
sublattice operator, 200 k-points.*

The Dirac points are now gapped, and the gap at $K$ and $K'$ is $0.9t$ for
$t_H=0.1$. With $t_H=0.05$ the gap is $0.45t$, meaning that the gap grows
linearly with the Haldane term, as $9t_H$ in the normalization of the **Haldane** field,
meaning that the mass at each valley is $4.5t_H$ and not the $3\sqrt{3}\,t_2$ of the
$\nu_{ij}=\pm 1$ convention. What matters is the color. At $K$ the
top of the valence band is on one sublattice, and at $K'$ it is on the other
one. The order of the two sublattices is inverted between the two valleys,
and this inversion is what gives rise to a topological gap. A plain
sublattice imbalance would also open a gap, but with the same color at $K$
and $K'$, so the two gaps can be told apart just by this plot.

## The Chern number

The Chern number $C$ is the integral of the Berry curvature of the occupied
bands over the Brillouin zone,

$$
C = \frac{1}{2\pi}\int_{BZ} \Omega(\mathbf k)\, d^2k ,
$$

and it is always an integer. It fixes the Hall conductivity of the insulator,
$\sigma_{xy} = C\, e^2/h$, so a nonzero $C$ is measured in transport as a
quantized anomalous Hall effect, and it implies chiral states at the edge.

We open the **Topology 2D** tab, set **Number of k-points** to 900, instead
of the default 400, keep **Operator** at None, and press **Chern number**.

![The Topology 2D tab](img/general/start_2d_topology_tab.png)

*The Topology 2D tab: the Berry curvature buttons, the $Z_2$ invariant and
the Chern number.*

![Berry curvature and Chern number](img/general/start_chern.png)

*Berry curvature of the occupied band of the Haldane model, Haldane 0.1,
spinless, 900 k-points, with the Chern number in the title.*

The map shows the Berry curvature over the Brillouin zone, in reduced
coordinates. It is peaked at the two valleys, and the two peaks have the same
sign, so they add up instead of canceling, and the integral gives $C=1$. Note
that **Number of k-points** is the total number of points of the mesh, so 900
means a mesh of 30 by 30. This is enough here because the gap is large. For a
small gap the curvature is concentrated near the valleys and a denser mesh is
needed.

Two quick checks are instructive. With **Hamiltonian type** set to Spinful,
the same Haldane term acts on both spin species, and we get $C=2$. Now we set
the Haldane term back to 0.0 and a **Sublattice imbalance** of 0.3 instead,
back in Spinless. The bands have a gap of $0.6t$, twice the imbalance, but
the curvature has opposite signs at $K$ and $K'$. As a result $C=0$, meaning
that this is a trivial insulator.

## Where to go next

The same Hamiltonian can be used on every other calculation tab, for instance
the DOS, the Fermi surface or the LDOS. [The window](interface.md) describes
the rest of the interface, and the page of the
[Sheets mode](modes/2d.md) lists what else it offers. To do the same
calculation in a script, the [pyqula code tab](pyqula-code.md) shows the
equivalent pyqula code of the terms we set.
