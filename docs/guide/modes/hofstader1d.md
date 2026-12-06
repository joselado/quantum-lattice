# Hofstadter butterflies

In this page we will see how to compute the spectrum of a ribbon as a function of an orbital magnetic field.

## What this mode is for

An electron on a lattice in a magnetic field picks up a phase on every hopping, the Peierls phase. When the flux through one plaquette is a rational fraction $p/q$ of the flux quantum, the unit cell becomes $q$ times larger and each band splits into $q$ subbands. Plotted against the field, these subbands draw a self-similar fractal, which is what is called the Hofstadter butterfly. At small field the same spectrum shows Landau levels, the flat bands that give rise to the quantum Hall effect measured in transport.

The question this mode answers is simple: how does the spectrum of a given lattice evolve as we sweep the field? We take a ribbon, finite in one direction and periodic in the other, so the field can take any value without building a magnetic supercell by hand.

![The Hofstader spectra tab of the mode](../img/hofstader1d/page-hofstadter.png)

*The page with the Hofstader spectra tab open, at its default values, on a graphene ribbon of width 30.*

## Setting up the system

The Geometry tab offers these lattices, each one cut into a ribbon:

- Graphene, the default, a honeycomb ribbon of the chosen width.
- Bilayer graphene AB and Bilayer graphene AA, two stacked honeycomb ribbons.
- Square, Triangular, Kagome and Lieb, cut from the 2D lattice.
- Honeycomb zigzag and Honeycomb armchair, honeycomb ribbons with a fixed edge termination.

Width sets the number of unit cells across the ribbon, 30 by default. Supercell repeats the cell along the ribbon. The general rules of the Geometry and Modify geometry tabs are in [Geometry](../geometry.md).

The Terms in the Hamiltonian tab has a single list of single-particle terms, with no sub-tabs. Two of them matter most here. Magnetic field is the orbital field, in flux quanta per unit area. The unit of length is the first-neighbor distance of the square and honeycomb lattices. As a result, for the square lattice the field is exactly the flux per plaquette. On the honeycomb lattices the flux per hexagon is $3\sqrt{3}/2\approx 2.6$ times the field, so their butterfly repeats at $B\approx 0.385$ and not at $B=1$. Interlayer hopping couples the two layers of the bilayer lattices. Every term is described in [Hamiltonian terms](../reference/terms.md).

This page has no Hamiltonian type selector, no self-consistent mean field and no pyqula code tab. The pages [Spinless, spinful and Nambu](../hamiltonian-type.md) and [Self-consistent mean field](../scf.md) do not apply here.

## Calculations

The Hofstader spectra tab is the one that defines the mode. For every value of the field between Initial B and Final B, in Number of B values steps, the Hamiltonian is rebuilt and its density of states is computed with the kernel polynomial method (KPM). The result is a map of the DOS, with the field on the horizontal axis and the energy on the vertical one. Its fields are

- Energy window and Number of energies: the energies of each DOS, from minus to plus the window. The energy resolution is 2 × window / number of energies.
- Number of iterations: the number of random vectors of the KPM trace. More vectors give less noise.
- Number of k-points: the number of k-points along the ribbon. They are drawn at random rather than on a regular mesh. The spectrum is not very sensitive to it.
- Mode: which states enter the DOS. All counts every state. Bulk keeps only the weight in the inner part of the ribbon. Edge keeps only the weight near its two edges.

Bulk and Edge are not separate calculations. They project the random vectors onto the inner or the outer sites, so the same spectrum is weighted differently. Bulk is the default because the edge states of a ribbon fill the gaps between Landau levels, and this hides the butterfly.

The other tabs work as on the other ribbon pages, and every button is described in [Calculation buttons](../reference/buttons.md).

- Structure: the lattice of the ribbon, repeated along its length.
- Bands: the band structure, colored by an operator (y-position, Sx, Sy, Sz or Valley).
- DOS Bands: a DOS resolved along the k-path, computed by exact diagonalization with a Lorentzian broadening. Note that the rescaling and the number of random vectors fields have no effect, since no KPM is used.
- DOS: the density of states, with an adjustable smearing.
- LDOS: the local density of states at several energies, shown in space.
- Site DOS: click a site in the structure to get the DOS on that site. It uses KPM, since ribbons at small field are wide.

## A result

![Hofstadter butterfly of a square-lattice ribbon](../img/hofstader1d/butterfly-square.png)

*Hofstadter spectrum of a square-lattice ribbon, Mode Bulk.*

The settings are lattice Square, Width 20, and in the Hofstader spectra tab Initial B 0.0, Final B 0.7, Number of B values 70, Energy window 4.2, Number of energies 200, Number of iterations 3, Number of k-points 10. It takes about a minute.

Let us read the map. At zero field we see the cosine band of the square lattice, from $-4t$ to $4t$. As the field grows, the bottom and the top of the band split into Landau levels, which fan out linearly in $B$. At larger field the levels merge into the butterfly: wide bands separated by gaps, with a pattern that is mirror symmetric around $B=0.5$. This symmetry is exact for two reasons. A flux of one flux quantum per plaquette gives the same phases as zero flux, and the spectrum at $-B$ is the same as at $B$. At $B=0.5$ the two central bands touch at $E=0$, which is the half-flux point of the square lattice. The fine structure is blurred by the energy resolution, here 0.042 in units of the hopping t. It is also blurred by the width, since 20 sites across the ribbon cannot hold a magnetic cell much larger than 20.

## What to watch for

The sweep writes every field value into the Magnetic field field, rounded to four decimals, and leaves it at the last one. After a sweep, every Bands, DOS or LDOS calculation therefore runs at Final B, so set the field back by hand.

The cost is linear in the Number of B values, in the Number of iterations and in the size of the ribbon. It also grows with the Number of energies, since the KPM resolution follows the energy grid. Halve the B values first while you explore. A grainy map means too few random vectors, and blurred levels mean too few energies for the window.

Small fields need wide ribbons. A Landau level only forms when the magnetic length, $\ell_B = 1/\sqrt{2\pi B}$ in the same unit of length, is much shorter than the width. At $B=0.01$ this gives $\ell_B \approx 4$, so a width of 30 is enough, while at $B=0.001$ it is not.

The DOS tab always uses energies from $-3.1$ to $3.1$, and only its smearing can be changed. On the square lattice, whose band reaches $\pm 4t$, the outer part of the spectrum is cut out of that plot. The Hofstader spectra tab has its own Energy window and does not have this limit.

Interlayer hopping is 0.0 by default. A Bilayer graphene lattice is then two decoupled monolayers, and its spectrum is that of graphene counted twice.

The two bilayer graphene lattices are built without sublattice labels. On them, Sublattice imbalance, Antiferromagnetism and Anti-Haldane are hidden, and the Valley operator is not offered, since none of them would do anything on that geometry. Haldane and Kane-Mele act on both honeycomb layers, so they are offered. On Square, Triangular and Kagome the honeycomb terms and the sublattice terms are hidden for the same reason. Lieb keeps only the sublattice terms.
