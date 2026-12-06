# Lattice gas

In this page we will see the Lattice gas mode, the first of the two classical models of the
app. It is not a tight-binding model: there are no electrons, no bands and no Hamiltonian
matrix. Each site of a lattice is either empty or occupied by one particle, for example an
adsorbed atom on a surface or a vacancy in a crystal, and the particles repel or attract their
neighbors. The question it answers is which arrangement of the particles has the lowest
energy at a given filling and temperature, and with which wavevector it orders.

## The model

Let us start with the simplest case, one particle per site at most and only first-neighbor
couplings. The occupation of site $i$ is $n_i$, equal to $0$ or $1$, and the energy of a
configuration is

$$
E = \sum_i \mu_i\, n_i + \sum_{i \neq j} J_{ij}\, n_i n_j ,
$$

where $\mu_i$ is the chemical potential of site $i$ and $J_{ij}$ is the coupling between sites
$i$ and $j$, meaning that two occupied sites at a distance $r_{ij}$ pay the energy $J_{ij}$.
The coupling is $J_1$ for first neighbors, $J_2$ for second neighbors and $J_3$ for third
neighbors. A positive $J$ is a repulsion and a negative $J$ an attraction. Note that the sum
runs over both orders of every pair, so each bond enters twice. Energies and temperatures are
in the same units as $J_1$, with $k_B=1$.

The number of particles is fixed. It is the filling, the fraction of the sites that are
occupied, times the number of sites. As a result a uniform chemical potential only adds a
constant to the energy and does not change which configuration wins. The chemical potential
matters only when it varies in space.

The way we find the low-energy configuration is a Metropolis Monte Carlo at fixed
temperature $T$. We start from a random configuration at the requested filling. At every
attempt one to three particles jump to random empty sites anywhere in the patch, which keeps
the filling. A move that lowers the energy is always accepted, and a move that raises it by
$\Delta E$ is accepted with probability $e^{-\Delta E/T}$. At $T=0$ the walk only goes
downhill. The temperature is the same for the whole run, there is no cooling schedule.

## Setting it up

The page has three tabs on the left.

- Geometry: the type of lattice (Chain, Square, Triangular, Honeycomb, Kagome or Lieb), the
  supercell size $n$ and the filling. The system is a finite patch of $n$ by $n$ rectangular
  cells with open boundaries ($n$ sites for the chain). For $n=10$ this gives 100 sites on
  the square lattice and 200 on the triangular lattice, whose rectangular cell holds two
  sites. The filling has to be strictly between 0 and 1, since a swap needs
  an occupied and an empty site.
- Interactions: the neighbor couplings, written as comma separated numbers
  `J1, J2, J3`, and the chemical potential profile. The profile is either one number or an
  expression in the site position, with `r[0]`, `r[1]` and `r[2]` the $x$, $y$ and $z$
  coordinates. For example `0.2*r[0]` is a potential that grows along $x$ and pushes the
  particles to the left side of the patch, which is centered at the origin.
- Anneal settings: the temperature $T$ (0.5 by default), the number of attempts (10000) and
  the number of snapshots (20). The snapshots are configurations recorded at evenly spaced
  attempts during the run, from the random start to the end.

![The Interactions tab of the Lattice gas mode](../img/latticegas/interactions-tab.png)

*The Interactions tab, with the neighbor couplings and the chemical potential profile.*

There are no Hamiltonian-type, SCF or pyqula-code tabs here, and no term is hidden for any
lattice. The shared workflow of [Running a calculation](../running.md) and
[Saving results](../saving.md) still applies.

## Calculations

There is no separate run button. The first click on Show configuration, Show relaxation or
Show correlator relaxation runs the Monte Carlo, and later clicks reuse it as long as no field
has changed. A changed field gives a new run from a new random start, so two runs with the
same fields differ in their details.

- Show structure, Show structure 3D (Structure tab): the finite patch of sites, before any
  particle is placed.
- Show configuration (Results tab): the final configuration, which is the picture an STM
  topography of an adsorbate layer gives. The occupied sites are drawn in black and the empty
  ones in white. In the light style of the plots the empty sites are then invisible, as in
  the pictures of this page, which were made with **Dark plots** switched off, see
  [The window](../interface.md). With **Dark plots** switched on, the default, the empty sites
  appear as white dots and the occupied ones are hard to see on the dark background.
- Show relaxation (Results tab): a slider over the snapshots of the run, with the
  configuration on the left and the energy against the attempt number on the right, marked at
  the current snapshot. A second slider sets the size of the dots.
- Show correlator relaxation (Results tab): the same Step slider, with the energy trace on the
  left and a correlation function on the right, and no configuration panel. For the 2D
  lattices the correlation function is the structure factor

  $$
  S(\mathbf q) = \frac{1}{N}\Big|\sum_i (n_i-\bar n)\, e^{-i\mathbf q\cdot\mathbf r_i}\Big|^2 ,
  $$

  on a square grid of $\mathbf q$ up to $2\pi/d$, with $d$ the first-neighbor distance. A
  peak at $\mathbf q$ means that the particles order with that wavevector, and it is what a
  diffraction experiment (LEED for a surface, X-rays) measures. The mean filling $\bar n$ is
  removed, so $S(\mathbf q=0)=0$ always. For the chain, which has no 2D map, it is instead
  the density-density correlator $\langle (n_i-\bar n)(n_j-\bar n)\rangle$ averaged over the
  pairs of the first eight neighbor shells, against the distance.

The buttons are also described in [Calculation buttons](../reference/buttons.md).

## An example: checkerboard order on the square lattice

Let us now take repulsive first neighbors at half filling on the square lattice. The
repulsion wants every occupied site to be surrounded by empty ones, and at half filling the
only way to do this is the checkerboard, which is what is called a commensurate charge order.
In terms of spins, $n_i=(1+s_i)/2$, this is the Ising antiferromagnet, with a bond coupling
$J_1/2$ in these units, so the order sets in below roughly $T\approx 1.1\,J_1$ in a large
system.

The settings are Square lattice, supercell size 10 (100 sites), filling 0.5, couplings
`1.0, 0.0, 0.0`, chemical potential 0, temperature 0.5, 10000 attempts and 20 snapshots,
which are the defaults apart from the lattice.

![Final configuration of the lattice gas on the square lattice](../img/latticegas/configuration-square.png)

*Show configuration: the occupied sites after 10000 attempts, a checkerboard with one defect.*

The final configuration is a checkerboard, with a single defect at the bottom right corner
where two occupied sites touch. The final energy is 2, meaning one repulsive bond counted
twice, while a perfect checkerboard has zero energy.

![Energy trace and structure factor of the lattice gas on the square lattice](../img/latticegas/correlator-relaxation-square.png)

*Show correlator relaxation at the last snapshot: the energy against the attempt number, and
$S(\mathbf q)$ of the final configuration.*

The energy falls quickly in the first thousand attempts, then in steps as the last domain
walls between the two checkerboards disappear, and is flat after roughly 5000 attempts. The
structure factor has four peaks at $\mathbf q=(\pm\pi,\pm\pi)$, the corners of the Brillouin
zone, meaning that the occupation changes sign from one site to the next along $x$ and $y$.
Moving the slider back to the first snapshot gives a flat, noisy $S(\mathbf q)$, the random
start.

## An example: filling 1/3 on the triangular lattice

Let us now take a lattice where the checkerboard is not possible. On the triangular lattice
with repulsive first neighbors, the filling 1/3 allows every particle to avoid all its
neighbors, and the particles order on one of the three sublattices. This is the
$\sqrt3\times\sqrt3$ order seen for adsorbates on a triangular surface.

The settings are Triangular lattice, supercell size 10 (200 sites), filling 0.333333 (67
particles), couplings `1.0, 0.0, 0.0`, chemical potential 0, temperature 0.2, 20000 attempts
and 20 snapshots.

![Relaxation of the lattice gas on the triangular lattice](../img/latticegas/relaxation-triangular.png)

*Show relaxation at the last snapshot: the occupied sites and the energy against the attempt
number.*

![Energy trace and structure factor of the lattice gas on the triangular lattice](../img/latticegas/correlator-relaxation-triangular.png)

*Show correlator relaxation at the last snapshot, for the same run.*

The energy falls fast in the first few thousand attempts and then in rare steps, and it ends
at 10, five repulsive bonds, and not at zero. The configuration shows why: the patch is split
into domains that use different sublattices, and the bonds sit on the walls between them.
The structure factor still has six peaks, at the corners of the hexagonal Brillouin zone,
$|\mathbf q| \approx 4\pi/3$ in units of the inverse first-neighbor distance, which is the
wavevector of the $\sqrt3\times\sqrt3$ order. The domains make each peak broad and split.
This is a typical result of a single walk at low temperature: the order is there locally, but
the domain walls do not heal within the run.

## What to watch for

- This is a finite patch with open boundaries, so there is no sharp transition. The sites at
  the edge have fewer neighbors and order less well. A larger supercell reduces this, and the
  number of sites grows as $n^2$.
- In one dimension there is no order at any $T>0$, so the chain shows only short-range
  correlations that decay with distance.
- The geometry decides whether the order is frustrated. The square and honeycomb lattices are
  bipartite, so at half filling the particles fill one of the two sublattices, which on the
  square lattice is the checkerboard. On the triangular and kagome lattices
  a repulsive $J_1$ cannot be satisfied on every bond at half filling, so expect many
  configurations with almost the same energy and no clean peak in $S(\mathbf q)$. On the
  triangular lattice the filling 1/3 orders instead in a $\sqrt3\times\sqrt3$ pattern, as in
  the triangular example above.
- The run is a single walk at one temperature. If the energy trace is still going down at
  the last attempt, the run has not converged, so increase the number of attempts. A too low
  temperature freezes the walk in a configuration with domain walls. If the final state has
  domains, more attempts or a slightly higher temperature, which lets the walls move, usually
  helps, and changing any field gives a new random start.
- The Monte Carlo is fast. The slow button is Show correlator relaxation the first time it is
  clicked for a run, since it computes $S(\mathbf q)$ on 3600 wavevectors for every snapshot.
  Its cost grows with the number of sites times the number of snapshots. Later clicks reuse
  it.
- [Saving results](../saving.md) keeps the final configuration and the energy trace, but not
  the snapshots. After Load results, Show configuration gives the loaded configuration. Show
  relaxation does not run again, so in a new session it shows no window, and after an earlier
  run in the same session it shows the snapshots of that earlier run next to the loaded energy
  trace. To see a relaxation, click Show correlator relaxation or change a field: both give a
  new Monte Carlo run with its snapshots, which replaces the loaded result.
- The couplings have the opposite sign convention to the [Ising model](latticeising.md):
  here a positive $J$ is a repulsion, there a positive $J$ is ferromagnetic.
