# Huge islands

In this page we will see the mode for very large flakes, islands of many thousands of sites, where exact diagonalization is no longer possible.

## What this mode models

The system is the same as in [Islands (0D)](0d.md), a finite flake cut from a two-dimensional lattice, but at sizes closer to a real nanostructure.
The question is what the density of states and its spatial map look like for a flake of tens of nanometers.
This is what STM and scanning tunneling spectroscopy measure on a real island.
To reach these sizes the mode uses a sparse spinless Hamiltonian and the kernel polynomial method (KPM).
The KPM is an expansion of the density of states in Chebyshev polynomials, and it needs only matrix-vector products.

## Setting up the island

The island is a polygon cut from a lattice, the same recipe as in the Islands mode.
The Common options tab has:

- **Lattice**: Honeycomb, Square, Triangular, Lieb or Kagome.
- **Rotation**: the angle of the polygon with respect to the lattice, in degrees. The default is 30.
- **Size**: the size of the polygon. For a Size $N$ the distance from the center to each edge is $1.5(N+1)$, in pyqula's unit of length, the first-neighbor distance on Honeycomb. Size 20 already gives about 4000 sites for the default triangle on the honeycomb lattice.
- **Remove single bonded**: removes the sites with a single bond, repeating until none is left. It is off by default, so unlike in the Islands mode the polygon keeps its dangling sites.

The Recipe tab has the **Number of edges** of the polygon, 3 by default.
The Geometry generation mode offers only Recipe, and the Target diameter and Desired diameter fields are greyed out and do nothing.
Show island draws the flake, which is the cheapest way to check its size and its edges before computing.

The Hamiltonian is a first-neighbor tight-binding model, always spinless, with these terms:

- **Sublattice imbalance**: an onsite energy of opposite sign on the two sublattices, which opens a trivial gap. Only on Honeycomb and Lieb, the lattices with two sublattices.
- **Haldane**: the complex second-neighbor hopping that turns graphene into a Chern insulator. Only on Honeycomb.
- **Magnetic field**: an orbital field through a Peierls phase, the flux that gives Landau levels in a large flake. It is in flux quanta per unit area, with the first-neighbor distance as the unit of length.
- **Crystal field**: an onsite energy set by how many neighbors each site has nearby, so in a flake it differs between the edge and the interior.

The Edge perturbation tab adds an onsite **Potential** on the edge sites, the sites with fewer than three neighbors, and Show edge atoms draws which sites get it.
This is a simple way to model a chemically different edge, for example a passivated one.
The meaning of each term is in [Hamiltonian terms](../reference/terms.md).
There is no Spinful or Nambu choice and no mean field in this mode.
The Terms in the Hamiltonian tab also shows a Fermi energy field, but this mode does not use it, so changing it has no effect.

![The Huge islands page, with the Edge perturbation tab and the DOS map tab.](../img/huge_0d/page-dos-map.png)

*The Huge islands page: the Edge perturbation tab on the top left, the Common options of the geometry on the bottom left, and the DOS map tab on the bottom right.*

## Calculations

There is no button to build the Hamiltonian: it is rebuilt by the first calculation after the geometry or a term changes.
The calculation tabs are:

- **Local DOS**: Compute DOS in certain atoms gives the DOS on a list of sites, by KPM, one curve per site next to their average. The sites are typed as indices, or picked with Select atoms. The fields are the number of Chebyshev polynomials, the energy cutoff, the number of energies and the smearing.
- **Total DOS**: Density of states gives the DOS of the whole island by stochastic KPM, the trace being estimated with random vectors. Iterations is the number of random vectors.
- **DOS map**: Compute spatially resolved DOS gives the local DOS on every site at one energy, the map that STM measures at that bias. Single shot gives one map at the energy of its tab. Movie computes a map at each energy of a range, saves one image per energy, and opens the last one.
- **DOS in a line**: Compute DOS in a line of atoms gives the local DOS along a line of sites, as a color map of energy and position, like a line of STS spectra. Select path draws the line on the island, Show path draws the sites it kept, and Width accepted is how far from the line a site can be.
- **Eigenvalues**: Show eigenvalues gives all the levels for fewer than 2000 sites, and otherwise only the Number of eigenvalues closest to zero energy, 40 by default.
- **Site DOS**: click a site or draw a lasso, and the KPM local DOS of the selection is recomputed.

The DOS map has two modes.
Eigen computes the Number of waves eigenstates closest to the energy and builds the map from them.
This is fast, and it is accurate as long as these states cover an energy window of several times the smearing.
Full inverts the whole Hamiltonian, which is exact but scales as the cube of the number of sites and needs a dense matrix in memory.
Note that neither mode uses KPM, unlike the other DOS tabs, so the smearing of the map is the width of a Lorentzian.

## Zero modes of a triangular graphene island

Let us take a honeycomb triangle.
A triangle with zigzag edges has more sites on one sublattice than on the other.
A bipartite lattice then has at least that difference in zero-energy states, localized at the edges.
With Rotation 0 the three edges of the triangle are zigzag.
The settings are Honeycomb, Size 20, Rotation 0, Number of edges 3, Remove single bonded unchecked, and all the terms at zero, which gives about 4000 sites.

![KPM density of states of a triangular honeycomb island.](../img/huge_0d/kpm-dos-zigzag-triangle.png)

*Total DOS with 500 polynomials, 20 iterations, 6000 energies and smearing 0.01.*

Away from zero energy this is the DOS of graphene, linear around zero and with the van Hove peaks at $\pm t$.
At zero energy there is a sharp peak, the zero modes of the triangle.
It takes a few seconds, and most of this time goes into building the island and its Hamiltonian.
With the default 100 iterations the curve is smoother, and the KPM part, five times longer, still takes well below a second.

![Spatial map of the zero-energy DOS of the same island.](../img/huge_0d/dos-map-zero-energy.png)

*DOS map, Single shot at energy 0, Full mode, smearing 0.01.*

The map shows where the zero modes live.
Most of the weight is on the two slanted edges and on the right corner, and the vertical edge carries much less.
The three edges run along zigzag directions, so the difference comes from where the polygon cuts the lattice, which decides the termination of each edge.
Show island shows the termination of each edge.
With four threads the Full map takes about 8 s on this size.
The Eigen mode with 100 waves takes about 3 s and gives the same edges, with more noise from site to site.

## What to watch for

- The KPM needs the whole spectrum inside a known window. The way we do this is by dividing the Hamiltonian by a scale, 1.1 times a bound on its spectrum computed from the Hamiltonian itself, the largest row sum of $\lvert H_{ij}\rvert$. As a result any island, crystal field, edge potential or sublattice imbalance fits, and the Density of states plot covers the whole spectrum. An energy cutoff of the local DOS beyond this window is reduced to it.
- The KPM energy resolution is set by the number of polynomials, roughly twice the scale divided by that number. For a honeycomb island the bound is about $3t$, so the scale is about $3.3t$, and 500 polynomials resolve roughly $0.013t$. A smearing smaller than this does not sharpen the curve.
- The stochastic trace has an error that goes down as one over the square root of the number of iterations, and it is smaller for a larger island.
- The memory of the Full DOS map grows as the square of the number of sites, about 250 MB for 4000 sites and 1.6 GB for 10000. Use Eigen for anything larger.
- A movie of 100 energies costs 100 single shots, so reduce the number of energies first.
- Haldane only appears for Honeycomb, and sublattice imbalance for Honeycomb and Lieb. A hidden term is off, so a sublattice imbalance or a Haldane value typed on Honeycomb is ignored on the other lattices.
- The edge potential acts on the sites with fewer than three neighbors, and this is the true edge only on Honeycomb, where a bulk site has three. On Lieb it also takes every bulk site with two neighbors, so the potential acts on two thirds of the sites of the flake. On Square, Triangular and Kagome it takes the corners and only part of the edge. Check with Show edge atoms before using it on these lattices.
- A change of the geometry or of a term rebuilds the Hamiltonian at the next calculation, and this clears the sites picked with Select atoms and Select path. Pick them again after the change, since site indices belong to one island. The settings of the calculation tabs, such as a smearing or an energy window, keep the island and the picked sites.

Saving and loading results works as in every mode, see [Saving your work](../saving.md).
