# Single impurities in a sheet

In this page we will now see how to compute the local density of states around a single impurity in an infinite two-dimensional lattice, the mode called Single impurities (sheet) in the Embedded impurities group of the sidebar.

## What this mode computes

The question is simple: what does an STM tip see around one adatom or one defect in an otherwise perfect crystal? A supercell calculation cannot answer it exactly, because the impurity is repeated in every supercell and it interacts with its own copies. This mode uses the Green's function embedding instead, meaning that the pristine crystal stays infinite and only one unit cell is changed.

The way we do this is by computing the local Green's function $G_0(E)$ of one unit cell of the pristine crystal. The rest of the infinite crystal acts on this cell as a self-energy $\Sigma(E)$. The impurity changes the Hamiltonian of the cell to $H_0^{\rm cell}+V$, and the Dyson equation gives the Green's function with the impurity,

$$G(E) = \left[E + i\delta - H_0^{\rm cell} - V - \Sigma(E)\right]^{-1},$$

meaning that the impurity is treated exactly, while the crystal around it is still infinite. The local density of states is $\rho_n(E) = -\frac{1}{\pi}{\rm Im}\,G_{nn}(E)$, which is in a first approximation what STM measures as $dI/dV$ at bias $E$ above site $n$. The smearing $\delta$ is the broadening of the energy, so it plays the role of the energy resolution of the tip.

The ribbon version of the same calculation is [Single impurities in a ribbon](ribbon_embedding.md).

## Setting it up

The page has the usual geometry tabs (see [Geometry](../geometry.md)), a Pristine Hamiltonian tab for the host and an Impurity tab for the defect.

![The single impurity page with the Impurity tab open.](../img/impurity_embedding/impurity-tab.png)

*The Impurity tab: impurity potential, impurity exchange and the picker for the impurity sites.*

The host is one of nine two-dimensional lattices: Single square, Square, Honeycomb, Honeycomb 4 sites, Honeycomb 6 sites, Triangular, Triangular tripartite, Kagome and Lieb. The Supercell field repeats the unit cell of the host, so the cell that contains the impurity becomes larger. You need it when you want to place several impurity sites, or a cluster of them, inside one cell.

The host Hamiltonian is always spinful, and the page has no Spinless, Spinful or Nambu selector (see [Spinless, spinful and Nambu](../hamiltonian-type.md) for what the selector does elsewhere). The terms of the host are the Fermi energy, the exchange field and the Rashba spin-orbit coupling on every lattice. The Haldane, anti-Haldane, Kane-Mele and anti-Kane-Mele terms appear only on the honeycomb lattices, because they are defined through the two sublattices of the honeycomb lattice. Note that a value typed in one of these fields on a honeycomb lattice stays in the hidden field, and on Kagome or Lieb it still enters the calculation, so set it to zero before you change the lattice. The sublattice imbalance and the antiferromagnetism appear on the honeycomb lattices and on the Lieb lattice, the lattices with a sublattice structure. Superconducting pairing is not offered, since the host is never a Nambu Hamiltonian. The meaning of each term is in [Hamiltonian terms](../reference/terms.md).

The default Fermi energy is $-3.5$, in units of the hopping $t$. This shifts all the bands down by $3.5$. For the square lattice, whose band goes from $-4$ to $4$, the energy zero is then close to the top of the band. Set the Fermi energy to $0$ when you want the energy zero at the center of the band, for example at the Dirac point of the honeycomb lattice.

The Impurity tab defines the defect.

- Impurity potential: an onsite energy $\epsilon$ added on the impurity sites, $10$ by default. A large positive value pushes the electrons away from the site, so you can think of it as a vacancy.
- Impurity exchange: a local exchange field $(J_x,J_y,J_z)$ on the impurity sites, a magnetic impurity that polarizes its own site and its neighborhood.
- Select the sites with impurities: opens a picker on the host unit cell, where you click the sites that carry the impurity. Without a choice, the impurity is on the first site of the cell.
- Supercell with impurities: fixed at $1$ and greyed out, so the impurity always lives in one cell of the host. Use the Supercell field of the Geometry tab to make that cell larger.

Note that removing atoms in the Modify geometry tab changes the pristine host, so the removed atom is missing in every unit cell of the infinite crystal. A single vacancy is an impurity with a large impurity potential instead.

There is no self-consistent mean field in this mode (see [Self-consistent mean field](../scf.md) for the modes that have it).

## Calculations

The buttons are summarized in [Calculation buttons](../reference/buttons.md), and how a calculation runs is in [Running a calculation](../running.md).

- Show structure, in the Pristine structure tab: plots the host lattice, repeated by the Supercell of that tab, to check the geometry before a calculation.
- Show structure 3D: the same lattice in an interactive 3D view.
- Show LDOS, in the Single LDOS tab: the LDOS around the impurity at one Energy, with the given Smearing, on a window of Number of unit cells around the impurity.
- Show LDOS, in the LDOS tab: the same map at several energies, evenly spaced between minus and plus the Energy window. Number of energies sets how many, and the tab has its own Smearing and Number of unit cells. The plot has a slider that moves through the energies. Next to the map it shows the density of states averaged over the sites of the map, as a function of energy. The chosen energy is marked on it by a red line.

## An example: a strong impurity in graphene

As a reference, let us put the default impurity, an impurity potential of $10$ on one site, in the honeycomb lattice. We take Lattice Honeycomb, Supercell $1$, Fermi energy $0$ and every other host term at zero. We first use the LDOS tab, with Energy window $0.5$, Number of energies $11$, Smearing $0.05$ and Number of unit cells $5$. The run takes a few seconds.

![LDOS around a strong impurity in graphene, and the DOS of the window.](../img/impurity_embedding/honeycomb-impurity-sweep.png)

*Energy sweep around an impurity potential of 10 in the honeycomb lattice, with the slider at $E=-0.1$.*

The density of states on the right, averaged over the sites of the map, is not the V shape of pristine graphene. There is a peak at $E=-0.1$, just below the Dirac point, and this peak is the impurity resonance, a quasi-localized state that a strong impurity creates in graphene. The map on the left shows its LDOS at the energy of the peak. The weight sits on the three first neighbors of the impurity, while the impurity site itself is dark. The plot opens with the slider at the lowest energy, and we moved it to $E=-0.1$. Note that the energies are $0.1$ apart, so the sweep fixes the position of the resonance only to within that step.

To see the resonance with a finer resolution, we use the Single LDOS tab with Energy $-0.1$, Smearing $0.03$ and Number of unit cells $7$.

![Single-energy LDOS around a strong impurity in graphene.](../img/impurity_embedding/honeycomb-impurity-ldos.png)

*LDOS at $E=-0.1$ around an impurity potential of 10 in the honeycomb lattice.*

What matters is that the bright sites all belong to the sublattice opposite to the impurity, and that the pattern has the threefold symmetry of the lattice. The three first neighbors are the brightest, with an LDOS more than ten times the one of the impurity site, and the three third neighbors come next. The weight decays slowly away from the impurity, since the resonance lives at an energy where graphene has almost no states to hybridize with. This sublattice pattern is the one STM sees around a hydrogen adatom or a vacancy in graphene.

## What to watch for

- There is no k-mesh to converge. The Green's function of the host is integrated adaptively in momentum, so the Smearing is the only accuracy knob. It sets both the energy resolution and the length over which features decay.
- For one impurity in a small cell the calculation is cheap. On the honeycomb lattice a single map takes a few seconds, also at the Dirac point $E=0$. This stays true with a Smearing as small as $0.002$ or with the default window of $21$ unit cells.
- If the calculation stops with a message that the Green's function is singular, the energy sits too close to a pole of the Hamiltonian. Raise the Smearing.
- The map covers Number of unit cells in each direction, so its cost grows quickly with that number. A large Supercell of the Geometry tab makes every cell of the map larger too. Start with a small window, for example $5$, and enlarge it once the energy and the smearing are right.
- The impurity sites must all be inside one unit cell of the host. To place two impurities far apart, enlarge the Supercell of the Geometry tab first, and then pick the sites.
- The chosen impurity sites are kept as a list of site numbers. After you change the lattice or the Supercell, pick the sites again, since the old numbers now point to other sites or to none.
- The color scale of the map is normalized to its maximum, so compare the pattern between energies and not the absolute value. The DOS panel of the LDOS tab is the one to look at for absolute changes.
- How to keep the results is in [Saving your work](../saving.md).
