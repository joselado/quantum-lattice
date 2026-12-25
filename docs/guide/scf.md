# Self-consistent mean field

In this page we will see how interactions enter a calculation, through a
self-consistent mean-field solution, and how the other buttons reuse this
solution.

## The idea

The question is what happens when electrons repel each other. An
interaction is a quartic term, a product of four creation and annihilation
operators. The quantum many-body problem it defines cannot be solved
exactly for a large system. The mean-field approximation replaces each
quartic term by bilinear terms, where one pair of operators is replaced by
its expectation value in the ground state. These expectation values are
the mean fields: the charge and magnetization on each site, and the
corresponding bond quantities.

The mean fields depend on the ground state, and the ground state depends on
the mean fields. So we start from a guess, diagonalize the Hamiltonian,
compute new mean fields, and repeat until nothing changes. This is what is
called a self-consistent solution. It is how interactions give rise to
symmetry-broken states, such as an antiferromagnet or a charge density wave.
We see them as a gap in the bands, which ARPES and STM measure. We also see
them as a pattern in the charge, which STM images, or in the magnetization,
which needs spin-polarized STM.
Note that the result is a single Slater determinant, so it captures ordered
states and misses quantum fluctuations. These matter most in one dimension
and near a phase transition.

The modes with interactions are Islands, Ribbons, Sheets, 3D crystals,
Films, Multilayer graphene, Hybrid ribbons and Hybrid films.

## The interaction terms

The **Many-body interactions** sub-tab of "Terms in the Hamiltonian" holds
the interactions, in two groups. All energies are in units of the hopping.

![The density-density interactions of the Sheets mode](img/general/wf_scf_basic.png)

*The Basic tab of the many-body interactions, with the density-density terms U, V1 and V2, the initial guess, the filling and the Solve SCF button.*

The density-density terms are

$$
U\sum_i n_{i\uparrow}n_{i\downarrow}
+ V_1\sum_{\langle i,j\rangle} n_i n_j
+ V_2\sum_{\langle\langle i,j\rangle\rangle} n_i n_j ,
$$

where $n_{i\uparrow}$ and $n_{i\downarrow}$ are the densities of up and down
electrons on site $i$ and $n_i$ is the total density. The sums run over
first and second neighbors. The Hubbard $U$ penalizes two electrons on the
same site, and it is the basic interaction behind mean-field magnetism, such
as Neel order at half filling. $V_1$ and $V_2$ penalize charge on neighboring
sites, and together with $U$ they can stabilize a charge-ordered state. A
positive value is a repulsion.

![The spin-spin interactions of the Sheets mode](img/general/wf_scf_spinspin.png)

*The Spin-spin tab, with the exchange couplings J1, J2 and J3.*

The spin-spin terms are

$$
J_1\sum_{\langle i,j\rangle}\vec S_i\cdot\vec S_j
+ J_2\sum_{\langle\langle i,j\rangle\rangle}\vec S_i\cdot\vec S_j
+ J_3\sum_{\langle\langle\langle i,j\rangle\rangle\rangle}\vec S_i\cdot\vec S_j ,
$$

a Heisenberg exchange between the electron spins on first, second and third
neighbors, with each bond counted once. Here $\vec S_i = c^\dagger_i (\vec\sigma/2) c_i$ is the
spin density of the itinerant electrons on site $i$, not a localized spin. The exchange
field is written with the Pauli matrices instead, and $\vec\sigma = 2\vec S$, so each
$\vec S$ brings a factor of 2 when the two are compared. $J>0$ is antiferromagnetic and $J<0$ is ferromagnetic. The
competition between $J_1$ and $J_2$ frustrates simple Neel order and can
favor non-collinear or spiral states. $U$ and $J_1$, $J_2$, $J_3$ need the
electron spin, so they are hidden for a Spinless Hamiltonian, see
[Spinless, spinful and Nambu](hamiltonian-type.md).

The **Filling** is the fraction of the states that are occupied, so $0.5$ is
half filling. Only its fractional part is used. The Islands mode also has an
extra-electron field, which adds electrons on top of the filling, so we can
dope the island one electron at a time.

## The mean-field switch

The **Include mean field (SCF)** switch at the bottom of the panel decides
whether the calculations use interactions at all. It starts off. The moment
one of U, V1, V2, J1, J2 or J3 becomes nonzero, it turns on by itself. If you
turn it off by hand, it stays off, and then every calculation uses the bare
single-particle Hamiltonian, whatever the interaction fields hold.

## The initial guess

**Initialization** picks the mean field the loop starts from. The loop
converges to a self-consistent state near its starting point. An interacting
model often has several of them, so a poor guess can end in a metastable
state rather than the ground state. In practice, start from the
order you expect, and compare the energies or the gaps of different
starting points if in doubt.

The menu always offers **random**. On top of it, the menu offers one guess
for each kind of order that the current page can describe. The guesses
ferro, a uniform magnetization, and rashba need spin. The guess imbalance
needs sublattices, and antiferro needs both spin and sublattices. Haldane,
kanemele and antihaldane need a honeycomb-derived lattice, and kanemele
needs spin too. The guesses swave and pwave need Nambu. So the menu
follows the lattice and the Hamiltonian type, and a guess appears and
disappears with the term it belongs to. If the guess you had picked is no
longer offered, the menu falls back to the first one available.

## Convergence

![The convergence settings of the Sheets mode](img/general/wf_scf_convergence.png)

*The Convergence tab of the many-body interactions.*

- **Mixing**: the fraction of the new mean field that replaces the old one
  at each step, $0.9$ by default. Lower it if the loop oscillates between
  two states. A very low value converges slowly and can run out of
  iterations.
- **Number of k-points**: the k-mesh used to compute the mean fields. Too
  coarse a mesh gives a wrong order parameter, and it can look converged.
  Increase it until the result stops changing.
- **Accuracy** (Sheets only): the loop stops when the mean field changes by
  less than this between two steps, $10^{-5}$ by default. The 3D crystals
  mode has no such field and uses the same criterion with a fixed
  $10^{-5}$.
- **Smearing**: a thermal broadening of the occupations inside the loop,
  which helps a metal to converge. The Sheets and 3D crystals pages do not
  have this field, since their solve uses no smearing.
- **Solver**: the algorithm of the loop. **linear_mixing**, the default, is
  the simple fixed-point iteration with the mixing above. **error_gradient**
  minimizes the self-consistency error directly, and can help where linear
  mixing does not converge. **krylov** is a Newton-Krylov root finder, which
  can need fewer steps for a large system, each step being more expensive.
  The choice applies to a normal-state Hamiltonian. With Nambu selected, the
  loop always uses the plain mixing, and the same happens on an older
  installation without the jax package.
- **Max iterations**: the largest number of steps, $100$ by default.

## When it does not converge

A loop that reaches Max iterations without converging is not thrown away.
The calculation keeps its last iteration, and a warning in the window says
so. The warning stays until you close it, so it is not lost while a plot is
opening. Note that every later button then uses this unconverged mean field
until a parameter changes. To get a converged answer, raise Max iterations,
lower Mixing, or try another Initialization.

## How the other buttons reuse the solution

**Solve SCF** on the Basic tab runs the loop at once, always from the
initial guess, so it is also the way to force a fresh solve. In the Sheets
mode it also names the symmetry-broken state it found, in the
**Identified mean field** line under the button. In the Ribbons mode a
running Solve SCF can be stopped with **Cancel calculation**, see
[Running a calculation](running.md).

In most cases you do not need to press it. With the switch on, every
calculation button (bands, DOS, Chern number, ...) checks first whether the
mean field is up to date. If nothing has been solved yet, or a parameter of
the Hamiltonian changed since the last solve, it runs the same loop first.
Then it computes on the self-consistent Hamiltonian. Otherwise it reuses
the last solution, so a series of plots costs one solve. What counts as a
change is any term, interaction or convergence field, the lattice, the
supercell, the Hamiltonian type and the atoms removed with the picker. A
value written by a sweep and one restored with **Load results** count in the
same way. A field changed while the loop runs also counts, so the next
button solves again with the new value.
Settings of the calculation tabs, such as the k-path or the broadening of a
DOS, do not trigger a new solve. Turning the switch off and on does not
either.
