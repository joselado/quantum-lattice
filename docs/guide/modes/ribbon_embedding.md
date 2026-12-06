# Single impurities in a ribbon

In this page we will now see how to compute the local density of states around a single impurity in an infinite one-dimensional ribbon or chain, the mode called Single impurities (ribbon) in the Embedded impurities group of the sidebar.

## What this mode computes

The question is what an STM tip sees around one impurity in a wire, a chain of atoms or a ribbon. An example is an adatom sitting on the edge of a graphene nanoribbon. The ribbon is infinite along its axis and only one unit cell carries the impurity. As a result, the impurity never interacts with copies of itself, as it would in a supercell calculation.

The way we do this is the Green's function embedding. The infinite pristine ribbon acts on one unit cell as a self-energy $\Sigma(E)$, and the impurity changes the Hamiltonian of that cell to $H_0^{\rm cell}+V$. The Dyson equation gives the Green's function with the impurity,

$$G(E) = \left[E + i\delta - H_0^{\rm cell} - V - \Sigma(E)\right]^{-1},$$

meaning that the impurity is treated exactly, while the ribbon on both sides of it stays infinite. The local density of states $\rho_n(E) = -\frac{1}{\pi}{\rm Im}\,G_{nn}(E)$ is, in a first approximation, what STM measures as $dI/dV$ above site $n$. In one dimension the self-energy of the two semi-infinite leads is computed exactly by decimation, so the only approximation is the smearing $\delta$, the energy resolution.

The two-dimensional version of the same calculation is [Single impurities in a sheet](impurity_embedding.md), which also explains the shared fields in more detail.

## Setting it up

The page has the usual geometry tabs (see [Geometry](../geometry.md)), a Pristine Hamiltonian tab for the host and an Impurity tab for the defect.

![The single impurity ribbon page with the Geometry tab open.](../img/ribbon_embedding/geometry-tab.png)

*The Geometry tab: lattice, ribbon width and supercell of the host.*

The host is one of eight lattices. Chain and Bichain, a chain with two sites per cell, are one-dimensional already and are used as they are. Honeycomb zigzag and Honeycomb armchair are graphene ribbons with zigzag or armchair edges. Square, Triangular, Kagome and Lieb are two-dimensional lattices that the page cuts into a ribbon. The Triangular lattice is built here with three sites in its unit cell. The Ribbon width sets how many unit cells wide the cut ribbon is. For the two honeycomb ribbons it counts blocks of four atoms, so a width of $6$ gives $24$ atoms across. Chain and Bichain ignore it. When a two-dimensional lattice is cut, the edge sites with a single bond are removed. The Supercell field repeats the unit cell along the ribbon axis, so the cell that contains the impurity becomes longer.

The host Hamiltonian is always spinful, and the page has no Spinless, Spinful or Nambu selector (see [Spinless, spinful and Nambu](../hamiltonian-type.md)). The Fermi energy, the exchange field and the Rashba spin-orbit coupling are there on every lattice. The Haldane, anti-Haldane, Kane-Mele and anti-Kane-Mele terms appear only for the two honeycomb ribbons. Note that a value typed in one of these fields on a honeycomb ribbon stays in the hidden field, and on the Kagome or Lieb ribbon it still enters the calculation, so set it to zero before you change the lattice. The sublattice imbalance and the antiferromagnetism appear for the honeycomb ribbons, the Lieb ribbon and the Bichain, the lattices with a sublattice structure. Superconducting pairing is not offered. The meaning of each term is in [Hamiltonian terms](../reference/terms.md).

The default Fermi energy is $-3.5$, in units of the hopping $t$, which shifts all the bands down by $3.5$. Note that the default lattice is the Chain, whose band goes from $-2$ to $2$. With this shift it lies between $-5.5$ and $-1.5$, so the default Energy $0$ is outside of the band and the first map shows only the tail of the smearing. Set the Fermi energy to $0$ when you want the energy zero at the center of the band, for example at the zero-energy edge states of a zigzag ribbon.

The Impurity tab is the same as in the sheet mode.

- Impurity potential: an onsite energy added on the impurity sites, $10$ by default, strong enough to act as a vacancy.
- Impurity exchange: a local exchange field $(J_x,J_y,J_z)$ on the impurity sites, a magnetic impurity.
- Select the sites with impurities: opens a picker on the host unit cell, where you click the sites that carry the impurity. Without a choice, the impurity is on the first site of the cell.
- Supercell with impurities: fixed at $1$ and greyed out. Use the Supercell field of the Geometry tab to make the impurity cell longer.

Removing atoms in the Modify geometry tab changes the pristine host, so the removed atom is missing in every unit cell of the infinite ribbon. There is no self-consistent mean field in this mode (see [Self-consistent mean field](../scf.md)).

## Calculations

The buttons are summarized in [Calculation buttons](../reference/buttons.md), and how a calculation runs is in [Running a calculation](../running.md).

- Show structure, in the Pristine structure tab: plots the ribbon, repeated by the Supercell of that tab, to check the width and the edges.
- Show structure 3D: the same ribbon in an interactive 3D view.
- Show LDOS, in the Single LDOS tab: the LDOS around the impurity at one Energy, with the given Smearing, on Number of unit cells along the ribbon.
- Show LDOS, in the LDOS tab: the same map at several energies, as many as Number of energies, evenly spaced between minus and plus the Energy window. A slider moves through the energies. A second panel shows the density of states averaged over the sites of the map, with the chosen energy marked by a red line.

## An example: an impurity on a zigzag edge

For concreteness, let us put the default impurity, an impurity potential of $10$, on the edge of a graphene zigzag ribbon. We take Lattice Honeycomb zigzag, Ribbon width $6$, Supercell $1$, Fermi energy $0$ and every other host term at zero. The first site of the cell is on the upper edge, so we keep the default impurity site. In the Single LDOS tab we use Energy $0$, Smearing $0.02$ and Number of unit cells $21$, and the run takes a few seconds.

![LDOS at zero energy around an edge impurity in a zigzag graphene ribbon.](../img/ribbon_embedding/zigzag-edge-impurity-ldos.png)

*LDOS at $E=0$ around an impurity potential of 10 on the upper edge of a zigzag ribbon of width 6.*

At zero energy the LDOS sits on the outermost sites of both edges, and these are the zigzag edge states. On the upper edge, the impurity site is dark, and the edge LDOS recovers over a few unit cells. It is about half of its full value two cells away from the impurity, and it is back to its full value after four cells. The lower edge does not change at all, since the edge states of the two edges hardly overlap in a ribbon of this width. This is the local suppression of the edge state that STM would see around an adatom on a zigzag edge.

## What to watch for

- There is no k-mesh to converge. The ribbon is integrated exactly by decimation, so the Smearing is the only accuracy knob. It sets the energy resolution and the length over which features decay along the ribbon.
- If the calculation stops with a message that the Green's function is singular, the energy sits too close to a pole of the Hamiltonian. Raise the Smearing.
- In one dimension the Friedel oscillations around an impurity in a metallic ribbon do not decay with the distance at a single energy. In the map they decay only because of the Smearing, so a smaller Smearing needs a longer window of unit cells to see the whole pattern.
- The impurity sites must be inside one unit cell of the host. To place two impurities far apart along the ribbon, enlarge the Supercell of the Geometry tab first, and then pick the sites.
- The chosen impurity sites are kept as a list of site numbers. After you change the lattice, the Ribbon width or the Supercell, pick the sites again, since the old numbers now point to other sites or to none.
- The map is normalized to its maximum, so compare the shape of the pattern between energies, and use the DOS panel of the LDOS tab for absolute changes.
- How to keep the results is in [Saving your work](../saving.md).
