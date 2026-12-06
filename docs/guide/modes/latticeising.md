# Ising model

In this page we will see the Ising model mode, the second classical model of the app. Each
site of a lattice carries a classical spin that points up or down, and the spins couple to
their neighbors and to an external field. There are no electrons and no bands here. The
question it answers is which magnetic order the couplings select at a given temperature and
field, and how a random configuration relaxes towards it.

## The model

The spin of site $i$ is $s_i=\pm 1$, and the energy of a configuration is

$$
E = -\sum_i b_i\, s_i - \sum_{i \neq j} J_{ij}\, s_i s_j ,
$$

where $b_i$ is the external field on site $i$ and $J_{ij}$ is the exchange coupling between
sites $i$ and $j$, $J_1$ for first neighbors, $J_2$ for second and $J_3$ for third. A
positive $J$ is ferromagnetic, meaning that aligned spins lower the energy, and a negative $J$
is antiferromagnetic. A positive field favors up spins. Energies and temperatures are in the
units of $J_1$, with $k_B=1$.

Note that the sum runs over both orders of every pair, so each bond enters twice. As a result
the temperatures are twice the ones of the usual convention with one term per bond. For the
square-lattice ferromagnet the critical temperature is $2\times 2.269\,J_1 \approx 4.54\,J_1$
here, and not $2.269\,J_1$.

The way we relax the spins is a Metropolis Monte Carlo at fixed temperature $T$, with
single-spin flips. We start from a random configuration with the requested initial
magnetization. At every attempt one random spin is flipped. The flip is always accepted if it
does not raise the energy, and accepted with probability $e^{-\Delta E/T}$ if it raises it by
$\Delta E$. The magnetization is not conserved, so it drifts to whatever value the couplings
and the field favor. The temperature is the same for the whole run, there is no cooling
schedule.

## Setting it up

The page has three tabs on the left.

- Geometry: the type of lattice (Chain, Square, Triangular, Honeycomb, Kagome or Lieb), the
  supercell size $n$ and the initial magnetization. The system is a finite patch of $n$ by
  $n$ rectangular cells with open boundaries ($n$ sites for the chain); for the square lattice
  and $n=10$ this gives 100 sites. The initial magnetization, the average spin between $-1$
  and $1$, only sets the random start: 0 gives half up and half down.
- Interactions: the neighbor couplings, written as comma separated numbers `J1, J2, J3`, and
  the external field profile. The profile is either one number or an expression in the site
  position, with `r[0]`, `r[1]` and `r[2]` the $x$, $y$ and $z$ coordinates. For example
  `0.5*(r[0]>0)` is a field only on the right half of the patch, which is centered at the
  origin. Unlike the chemical potential
  of the [Lattice gas](latticegas.md), a uniform field does change the result, since the
  magnetization is free.
- Anneal settings: the temperature $T$ (3.0 by default, below the ordering temperature of the
  square ferromagnet), the number of attempts (10000) and the number of snapshots (20),
  configurations recorded at evenly spaced attempts during the run.

![The Anneal settings tab of the Ising model mode](../img/latticeising/anneal-settings-tab.png)

*The Anneal settings tab, with the temperature, the number of attempts and the number of
snapshots.*

Each attempt tries to flip one spin, so the number of attempts divided by the number of
sites is the number of Monte Carlo sweeps: 10000 attempts on 100 sites are 100 sweeps. There
are no Hamiltonian-type, SCF or pyqula-code tabs here, and no term is hidden for any
lattice. The shared workflow of [Running a calculation](../running.md) and [Saving
results](../saving.md) still applies.

## Calculations

There is no separate run button. The first click on Show configuration, Show relaxation or
Show correlator relaxation runs the Monte Carlo, and later clicks reuse it as long as no field
has changed. A changed field gives a new run from a new random start.

- Show structure, Show structure 3D (Structure tab): the finite patch of sites.
- Show configuration (Results tab): the final spins over the lattice, up and down in two
  colors. This is the picture a magnetic imaging probe, such as spin-polarized STM or
  magnetic force microscopy, gives of the domains.
- Show relaxation (Results tab): a slider over the snapshots, with the spins on the left (red
  up, blue down) and, on the right, the energy and the total magnetization $M=\sum_i s_i$
  against the attempt number, marked at the current snapshot. The magnetization is what a
  magnetometer measures. A second slider sets the size of the dots.
- Show correlator relaxation (Results tab): the same Step slider, with the energy and
  magnetization traces on the left and a correlation function on the right, and no spin
  panel. For the 2D lattices the correlation function is the structure factor

  $$
  S(\mathbf q) = \frac{1}{N}\Big|\sum_i (s_i-\bar s)\, e^{-i\mathbf q\cdot\mathbf r_i}\Big|^2 ,
  $$

  on a square grid of $\mathbf q$ up to $2\pi/d$, with $d$ the first-neighbor distance, which
  is what neutron diffraction measures as magnetic Bragg peaks. For the chain it is the
  spin-spin correlator $\langle (s_i-\bar s)(s_j-\bar s)\rangle$ averaged over the pairs of the
  first eight neighbor shells, against the distance.

The buttons are also described in [Calculation buttons](../reference/buttons.md).

## An example: the square-lattice ferromagnet

Let us now take the simplest case, the ferromagnet on the square lattice below its ordering
temperature. The settings are Square lattice, supercell size 10 (100 sites), initial
magnetization 0, couplings `1.0, 0.0, 0.0`, field 0, temperature 3.0, 10000 attempts and 20
snapshots, which are the defaults apart from the lattice. The plots of this page were made
with **Dark plots** switched off, see [The window](../interface.md), so the energy trace is
black here and light gray in the dark style.

![Relaxation of the square-lattice Ising ferromagnet](../img/latticeising/relaxation-square.png)

*Show relaxation at the last snapshot: the final spins, and the energy and the total
magnetization (blue) against the attempt number.*

The run starts from $M\approx 0$, and $M$ grows to about 100, all the spins up, within roughly
3000 attempts, which is 30 sweeps. The energy falls in the same range. After that both
fluctuate around their equilibrium values, since at $T=3.0$ some flips that cost energy are
still accepted. In this run two spins at the right edge are down, because an edge site has
fewer neighbors and flips more easily. With zero field the up and the down state have the
same energy, so another run can just as well end with all the spins down.

## An example: the Néel order on the square lattice

Let us now change the sign of the coupling. With $J_1<0$ on the square lattice neighboring
spins want to be antiparallel, and since the lattice is bipartite all the bonds can be
satisfied at once. This is the Néel state, which has zero magnetization and is invisible to a
magnetometer, so we follow it with the structure factor instead.

The settings are Square lattice, supercell size 10 (100 sites), initial magnetization 0,
couplings `-1.0, 0.0, 0.0`, field 0, temperature 1.0, 20000 attempts and 20 snapshots.

![Relaxation of the square-lattice Ising antiferromagnet](../img/latticeising/correlator-relaxation-square-afm.png)

*Show correlator relaxation at the last snapshot: the energy and the magnetization (blue)
against the attempt number, and $S(\mathbf q)$ of the final spins.*

The energy falls in steps and reaches $-360$ after roughly 6500 attempts. This is exactly the
energy of a perfect Néel state on this patch, 180 bonds of $-1$ each counted twice, meaning
that the last domain wall has gone. After that nothing moves, since at $T=1.0$ a single flip
in the bulk costs 16 and is almost never accepted. The magnetization fluctuates by a few
spins around zero during the relaxation and stays at zero at the end. The structure factor
has four sharp peaks at $\mathbf q=(\pm\pi,\pm\pi)$, the corners of the Brillouin zone,
which are the magnetic Bragg peaks a neutron diffraction experiment would see.

## What to watch for

- A ferromagnet shows no peak in $S(\mathbf q)$. The mean spin $\bar s$ is removed, so
  $S(\mathbf q=0)=0$ by construction, and a nearly uniform state gives only weak noise from
  the few flipped spins. For a ferromagnet we read the magnetization trace instead. The
  structure factor is the tool for an antiferromagnet, as in the Néel example above.
- This is a finite patch with open boundaries, so there is no sharp transition, and the edge
  spins order less well. A larger supercell reduces this, and the number of sites grows as
  $n^2$.
- The chain has no order at any $T>0$, only short-range correlations.
- The geometry decides whether an antiferromagnet is frustrated. Square and honeycomb are
  bipartite and order in a Néel state. On the triangular and kagome lattices a negative $J_1$
  cannot be satisfied on every bond, so the run ends in one of many configurations with
  almost the same energy, without a clean peak in $S(\mathbf q)$.
- The run is a single walk at one temperature. If the traces still drift at the last attempt,
  increase the number of attempts. A low temperature can freeze domains of up and down spins
  that do not heal within the run, and the magnetization then stays below its saturated value.
- The Monte Carlo is fast. The slow button is Show correlator relaxation the first time it is
  clicked for a run, since it computes $S(\mathbf q)$ on 3600 wavevectors for every snapshot.
  Later clicks reuse it.
- [Saving results](../saving.md) keeps the final spins, the energy and the magnetization
  traces, but not the snapshots. After Load results, Show configuration gives the loaded
  spins. Show relaxation does not run again, so in a new session it shows no window, and after
  an earlier run in the same session it shows the snapshots of that earlier run next to the
  loaded traces. To see a relaxation, click Show correlator relaxation or change a field: both
  give a new Monte Carlo run with its snapshots, which replaces the loaded result.
- The couplings have the opposite sign convention to the [Lattice gas](latticegas.md), where a
  positive $J$ is a repulsion.
