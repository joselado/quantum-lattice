# Transition metal dichalcogenides

In this page we see the mode for a monolayer transition metal dichalcogenide, a built-in model of NbSe$_2$ with Ising spin-orbit coupling, a charge density wave and superconductivity.

## The system and the question

Monolayer NbSe$_2$ is a metal with a single band crossing the Fermi level. This band has Fermi pockets around $\Gamma$ and around the two valleys $K$ and $K'$. The mode answers one question: how does this band change when we add the ingredients of the real material? These are the Ising spin-orbit coupling, the $3\times 3$ charge density wave, a magnetic field and s-wave pairing. What we compute are band structures, densities of states and Fermi surfaces, which compare directly with ARPES, with STM spectra and with quantum oscillations.

Unlike the generic lattice modes, there is no lattice to choose here. The model is a triangular lattice with one spin-degenerate orbital per site, and its hoppings up to the fifth neighbor are fitted to the band structure of NbSe$_2$. The hoppings are normalized so that the largest one is 1, and every energy of this page is in units of that hopping. The band is set at half filling, the filling of NbSe$_2$, after the spin-orbit, charge density wave, exchange and Rashba terms are added. Only the Fermi energy shift and the pairing come after this step, so the Fermi energy field is the only way to dope the system.

## Setting it up

The page has no Geometry tab. All the physics is in the Terms in the Hamiltonian tab, and every field there is a term added on top of the NbSe$_2$ band.

![The Terms in the Hamiltonian tab of the transition metal dichalcogenide mode](../img/tmdc/terms.png)

*The Terms in the Hamiltonian tab, with the formula of each term next to its field.*

The fields are the following.

- **Fermi energy**: a rigid shift of the band with respect to the Fermi level, so it dopes the half-filled band. A positive value moves the band up and removes electrons, meaning hole doping. Use it to move the Fermi level across the pockets. The exchange field and the Rashba term never dope the system, since the filling is fixed after them.
- **Ising SOC**: the spin-orbit coupling of a monolayer without inversion symmetry, $\lambda_{SOC}\,\tau_z s_z$, meaning that the spin is pinned out of plane with a sign that is opposite in the two valleys. It locks spin and valley together, and it is the reason why the in-plane critical field of monolayer NbSe$_2$ is so large. This formula is the low-energy form near $K$. In the model the term is a first-neighbor imaginary hopping times $s_z$, so note that the field is not the Ising energy: the spin splitting at $K$ is $2.61$ times the field, and not twice the field.
- **Charge density wave**: a $3\times 3$ modulation of the onsite energy with zero average, with the amplitude you give. A nonzero value makes the unit cell nine times larger, so the band folds into nine bands for each spin. In the current version a nonzero value stops every calculation with an error, see the section What to watch for.
- **Exchange field**: a Zeeman field $(J_x, J_y, J_z)$, three numbers separated by commas. An out-of-plane field adds to the Ising splitting in one valley and subtracts in the other, and an in-plane field competes with it.
- **Rashba**: the spin-orbit coupling of a broken mirror symmetry, for instance from a substrate or a gate.
- **swave pairing**: an onsite s-wave pairing amplitude $\Delta$. A nonzero value turns the Hamiltonian into a Bogoliubov-de Gennes Hamiltonian, the BdG Hamiltonian with electrons and holes. With it we can study the superconducting gap and its interplay with the Ising coupling.

The page has no selector for spinless, spinful or Nambu, since the model decides it: it is spinful, and it becomes Nambu exactly when the pairing is nonzero. The meaning of the three types is in [Spinless, spinful and Nambu](../hamiltonian-type.md), and the formula of every term is in the [term reference](../reference/terms.md).

## Calculations

The calculation tabs are the ones of a 2D sheet, and each button is described in the [button reference](../reference/buttons.md).

- **Structure**: the lattice in 2D or in 3D, with the supercell you choose for the plot.
- **Bands**: the band structure along $\Gamma$-$K$-$M$-$K'$-$\Gamma$, colored by an operator. Use Sz to see the spin-valley locking, and valley to separate the two valleys.
- **DOS Bands**: the spectral function along the same path, the band structure as ARPES sees it, with a broadening.
- **DOS**: the density of states, computed by exact diagonalization on a k-mesh, by Green's functions or by the kernel polynomial method, and optionally projected on an operator.
- **LDOS**: the local density of states in real space at several energies, as STM measures it. It is uniform without a charge density wave, and a charge density wave would give it a $3\times 3$ pattern.
- **FS**: the Fermi surface, the spectral weight on a k-mesh at energies inside a window, together with the density of states.
- **Topology 2D**: the Berry curvature along the path and on the Brillouin zone, the $Z_2$ invariant and the Chern number. The operator restricts the Berry curvature and the Chern number to the Sz or Valley sector. With an operator the integral is not quantized, so the title of the plot calls it the Sz-weighted or Valley-weighted Berry flux, with three decimals, and without an operator it gives the Chern number with three decimals. The $Z_2$ invariant needs a gap at the Fermi level, so on the metallic NbSe$_2$ band it stops with an error until a gap is opened, for instance by the pairing.
- **SDOS**: the k-resolved density of states at the surface of the semi-infinite system, in a window around the Fermi level.
- **Site DOS**: click a site in the structure plot to get the density of states on that site.

The way we do a calculation is explained in [Running a calculation](../running.md), and the results are kept as explained in [Saving your work](../saving.md). There is no self-consistent mean field in this mode.

## Spin-valley locking in the bands

Let us see the effect of the Ising spin-orbit coupling first, since it is the property that separates a monolayer from the bulk. We set Ising SOC to 1.0 and leave all the other terms at zero. In the Bands tab we choose Sz as the operator and 120 k-points, and press Band structure.

![Band structure of the NbSe2 model with Ising spin-orbit coupling, colored by Sz](../img/tmdc/bands-sz-ising.png)

*Bands with Ising SOC = 1.0, colored by Sz, 120 k-points.*

The band is split in two. The splitting is largest at $K$ and $K'$ near the top of the band, roughly 2.6 in units of the hopping. What matters is that the order of the two spin bands is opposite in the two valleys. At $K$ the spin-down band (blue) is above, and at $K'$ the spin-up band (red) is above. This is the spin-valley locking. At $\Gamma$ and at $M$ the splitting vanishes, as time-reversal symmetry requires at these two points, so the Ising coupling is strongest near the valleys. The shaded area is the occupied part of the band. The band has its maxima at $\Gamma$ and at the valleys, so the empty states form hole pockets around $\Gamma$ and around $K$ and $K'$, as in NbSe$_2$.

## The Fermi surface

We keep Ising SOC = 1.0 and go to the FS tab. We set 30 k-points, a smearing of 0.2 and the default energy window of 4.0, and press Show Fermi surface.

![Fermi surface of the NbSe2 model with Ising spin-orbit coupling](../img/tmdc/fermi-surface.png)

*Spectral weight in k-space at the energy closest to zero (0.04), with Ising SOC = 1.0, 30 k-points and a smearing of 0.2.*

The bright contours are the Fermi surface. We see the pocket around $\Gamma$, at the center, and the pockets around the zone corners, the valleys $K$ and $K'$. The plot opens at the lowest energy of the energy window, so we move the energy slider to the value closest to zero, 0.04 here. A second panel shows the density of states, where a red line marks the chosen energy. In the current version the window opens only after a density of states was computed on the same page. Its second panel then shows that earlier density of states. So we press Density of states in the DOS tab first. A broadening of 0.2 with 30 k-points gives smooth but wide contours. Spin-split pockets are only resolved with a smaller smearing and a denser k-mesh, which costs roughly the square of the number of k-points.

## What to watch for

- **The charge density wave does not run in the current version.** Any nonzero value of the field makes the calculation stop with an error. Keep the field at zero until this is fixed.
- **The charge density wave is expensive.** Once it runs, a nonzero CDW makes a cell of nine sites. With spin and pairing every k-point needs a matrix of 36 by 36, against 4 by 4 without the charge density wave, so start with small k-meshes.
- **The Hamiltonian type follows the pairing.** The operator menus show only what makes sense for the current type: the hole projector appears only when the pairing is nonzero, and the menus update when you edit the pairing field. The sublattice operator never appears, since the model has one site per cell.
- **The energy unit is the largest hopping**, not the bandwidth. The band spans about 9 in these units, so a pairing of 0.1 is already a large gap compared with the real material.
- **The zero of energy is approximate.** The half filling is found on a coarse k-mesh of 10 by 10 points, so the Fermi level can sit slightly off the exact half filling.
- **No lattice term is hidden here**, since there is no lattice choice. All six fields are always visible. The operator menus offer Sz and the valley operator, since the triangular lattice of NbSe$_2$ has the two valleys $K$ and $K'$.
