# Heavy fermion Kondo lattice

In this page we see the mode for a Kondo lattice, a 2D lattice of conduction electrons coupled to a lattice of localized moments, treated as two hybridized bands.

## The system and the question

A heavy fermion material has two kinds of electrons: dispersive conduction electrons, and localized electrons, for instance of an f shell, that carry a magnetic moment. The Kondo coupling between the two screens the moments, and at low temperature the localized electrons join the Fermi sea as a very flat band. The mode answers the question of how this flat band and its hybridization gap look on a given lattice. What we compute are band structures, densities of states and Fermi surfaces, which compare with ARPES, with the sharp zero-bias peak that STM sees in Kondo lattices, and with QPI maps.

The way we do this is by a mean-field picture of the Kondo lattice. Every site of the conduction lattice gets a partner, a localized fermion that you can think of as the spinon of the local moment. The localized fermions sit on a copy of the lattice, and their band is set to half filling. Each one is coupled to the conduction electron below it by a hybridization $\gamma$. This is what is called the hybridization picture of the Kondo lattice, and $\gamma$ plays the role of the Kondo mean field. The Hamiltonian is always spinful, it is never Nambu, and it is not solved self-consistently: $\gamma$ is a parameter you give.

## Setting it up

The Geometry tab offers the conduction lattice and its supercell, periodic in 2D: Triangular (the default), Honeycomb, Honeycomb 4 sites, Honeycomb 6 sites, Square, Single square, Triangular tripartite, Kagome and Lieb. The Modify geometry tab removes sites, as described in [Geometry](../geometry.md). A removed site takes away its conduction electron and its localized partner together.

![The Terms in the Hamiltonian tab of the heavy fermion mode](../img/heavyfermion/terms.png)

*The Terms in the Hamiltonian tab, with the four fields of the Kondo lattice and the formula of each.*

The Terms in the Hamiltonian tab has four fields.

- **Hoppings**: the hoppings of the conduction electrons, in units of the hopping t. A list separated by commas gives the first-neighbor, second-neighbor and further hoppings.
- **Fermi energy**: a rigid shift of the conduction band only, upward for a positive value. The localized band stays at the Fermi level, so this field moves the crossing of the two bands in k-space.
- **Kondo hybridization**: the amplitude $\gamma$ that couples each conduction electron to its localized partner, $\sum_{\alpha s}\gamma\, c^\dagger_{\alpha s} f_{\alpha s} + \text{h.c.}$. It is diagonal in spin, the mean-field form of the Kondo coupling $J_K$, and not a spin exchange $J_K\,\mathbf S\cdot\mathbf s$. With $\gamma = 0$ the localized band is exactly flat at zero energy and does not see the conduction electrons.
- **Spinon Kondo dispersion**: a first-neighbor hopping $\mathcal J$ between the localized fermions, $\sum \mathcal J f^\dagger_{\alpha s} f_{\beta s}$. It is diagonal in spin and gives the localized band a dispersion, of width $8\mathcal J$ on the square lattice. It is a single-particle hopping and not a spin exchange, so it does not order the moments by itself.

The formula of each term is in the [term reference](../reference/terms.md). The page has no selector for spinless, spinful or Nambu and no mean-field tab, see [Spinless, spinful and Nambu](../hamiltonian-type.md) and [Self-consistent mean field](../scf.md) for what these are in the other modes.

## Calculations

The calculation tabs are the ones of a 2D sheet, and each button is described in the [button reference](../reference/buttons.md). Several menus offer two operators specific to this mode: dispersive_electrons projects on the conduction electrons, and kondo_sites projects on the localized fermions. They tell us how much localized character a state has.

- **Structure**: the two layers of the lattice in 2D or in 3D. The localized fermions sit on a copy of the conduction lattice, displaced out of the plane.
- **Bands**: the band structure along a k-path, colored by None, dispersive_electrons or kondo_sites.
- **DOS Bands**: the spectral function along the same path with a broadening, the band structure as ARPES sees it, with the same three operators and dispersive_electrons as the default.
- **DOS**: the density of states, by exact diagonalization on a k-mesh, by Green's functions or by the kernel polynomial method, optionally projected on one of the shared operators.
- **LDOS**: the local density of states in real space at several energies, as STM measures it.
- **FS**: the Fermi surface on a k-mesh, projected on dispersive_electrons by default, or on kondo_sites, or not projected with None.
- **QPI**: a nesting function of the clean bands, which counts pairs of states at $\mathbf k$ and $\mathbf k+\mathbf q$, one below and one above the chosen energy, weighted by a Lorentzian in their energy difference. It is a first look at the quasiparticle interference that STM sees around impurities, but no impurity enters the calculation. Note that the axes are the momentum transfer $\mathbf q$, even if they are labelled $k$.
- **SDOS**: the k-resolved density of states at the surface of the semi-infinite system.
- **Site DOS**: click a site in the structure plot to get the density of states on that site.

The way we do a calculation is explained in [Running a calculation](../running.md), and the results are kept as explained in [Saving your work](../saving.md).

## The heavy band

Let us start with the simplest case, the triangular lattice with a first-neighbor hopping of 1. We set the Kondo hybridization to 0.3 and leave the spinon dispersion at zero. In the Bands tab we choose kondo_sites as the operator and 150 k-points, and press Band structure.

![Band structure of the Kondo lattice on the triangular lattice, colored by the weight on the localized sites](../img/heavyfermion/bands-kondo.png)

*Bands of the triangular Kondo lattice with Kondo hybridization 0.3 and 150 k-points, colored by kondo_sites (red: localized, blue: conduction).*

The conduction band, in blue, spans from -3 to 6, and the localized band, in red, is flat at zero energy. Where the two would cross, between $\Gamma$ and $K$ and between $K'$ and $\Gamma$, they repel each other and exchange their character: the color changes from blue to red across the crossing. As a result, the band at the Fermi level is very flat over most of the Brillouin zone, with a mostly localized character, and this is the heavy band. Its small dispersion means a large effective mass, which is what specific heat and quantum oscillations measure. The direct gap at the crossing is roughly $2\gamma$. The indirect gap between the two hybridized bands is much smaller, of the order of $\gamma^2$ divided by the conduction bandwidth.

## The density of states

We keep the same Hamiltonian and go to the DOS tab. We set 60 k-points, a smearing of 0.03 and the ED mode, and press Density of states.

![Density of states of the triangular Kondo lattice](../img/heavyfermion/dos-kondo.png)

*Density of states with Kondo hybridization 0.3, ED mode, 60 k-points, smearing 0.03.*

The conduction band gives the low and wide background, with the van Hove peak of the triangular lattice near -2. The heavy band gives the sharp peak at the Fermi level, the analogue of the zero-bias Kondo peak that STM measures in heavy fermion compounds. Note that the hybridization gap is not resolved here: it is narrower than the smearing of 0.03, and the small wiggles of the curve come from the coarse k-mesh. Resolving the gap needs a smearing well below $\gamma^2$ over the bandwidth and a much denser k-mesh.

## What to watch for

- **The system has four states per site.** Each site carries a conduction electron and a localized fermion, both with spin, and the Hamiltonian is stored as a dense matrix. A supercell of $n\times n$ cells costs roughly $n^6$ per k-point, so keep the supercell small.
- **The hybridization gap is small.** It scales as $\gamma^2$ over the bandwidth, so the DOS and the Fermi surface need a small smearing and a dense k-mesh to show it. A large smearing gives a single peak instead of a gap.
- **The localized band is set to half filling.** With zero spinon dispersion it is flat exactly at zero energy. With a nonzero dispersion on a lattice that is not bipartite, such as the triangular one, half filling is not the center of the band. As a result, the localized band is not symmetric around the Fermi level. Only the conduction electrons follow the Fermi energy field, so this field tunes where the heavy band forms in k-space, and not the energy of the localized level.
- **The shared operator menu of the DOS tab follows the lattice.** The valley operator appears only on honeycomb lattices and the sublattice operator only on lattices with sublattices. The dispersive_electrons and kondo_sites menus of the other tabs are always available.
- **The Fermi surface needs a density of states first.** In the current version the FS window opens only after a density of states was computed on the same page. Its second panel then shows that earlier density of states. Press Density of states in the DOS tab before Show Fermi surface.
- **No term field is hidden on any lattice**, since the four fields of this mode make sense on every lattice.
