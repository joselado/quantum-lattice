# Spin spirals

In this page we will see the mode for electrons moving in a lattice with a conical spin
spiral, a magnetic texture whose moments rotate from site to site.

## What it models

The question here is how a non-collinear magnetic order changes the electronic structure,
and how it shows up in the local density of states that spin-polarized STM measures. The
order is imposed and not solved for: we state the texture, and the mode builds the
Hamiltonian of electrons that feel it. There is no self-consistent calculation in this mode,
and the Hamiltonian is always spinful.

The texture enters as an exchange field that changes direction from site to site,

$$
H_J = J \sum_i \mathbf{m}_i \cdot \boldsymbol{\sigma}_i ,
\qquad
\mathbf{m}_i = \sin\theta \left( \cos\phi_i\, \mathbf{u}_1 + \sin\phi_i\, \mathbf{u}_2 \right)
+ \cos\theta\, \mathbf{u}_3 ,
\qquad
\phi_i = \mathbf{Q}\cdot\mathbf{r}_i ,
$$

where $J$ is the spiral exchange, $\boldsymbol{\sigma}_i$ the spin of the electron on site
$i$, $\mathbf{u}_1$ and $\mathbf{u}_2$ span the plane in which the moments rotate,
$\mathbf{u}_3$ is the cone axis normal to that plane, $\theta$ is the cone angle and
$\mathbf{Q}$ the spiral wavevector. This means that the moment turns by an angle
$\mathbf{Q}\cdot\mathbf{r}$ as we move by $\mathbf{r}$, and is tilted towards the cone axis
by $90^\circ-\theta$. For $\theta=90^\circ$ this is a flat spiral lying in the plane, and for
$\theta=0$ it is a plain ferromagnet along the cone axis.

## Setting it up

The **Spin spiral** tab holds the texture.

- **Lattice**: a linear Chain or a Triangular lattice. Both have one site per unit cell, so
  every site has exactly one spiral phase.
- **Spiral wavevector**: the wavevector $\mathbf{Q}$, in fractional units of the reciprocal
  lattice vectors, one number per periodic direction. The chain only reads the first
  number, so the default `0.25, 0.0` is a valid input for both lattices, and `0.25` means
  that the moments make one full turn every four unit cells. The spiral is built
  explicitly in real space, so only wavevectors with a whole number of turns in the cell
  can be represented. The value you type is snapped to the nearest fraction whose
  denominator is at most Max. supercell, and the matching supercell is built for you.
- **Max. supercell**: the largest number of unit cells the supercell may span along each
  direction. It limits how closely an arbitrary wavevector is approximated: a larger value
  gets closer to what you asked for, at the price of a bigger system.
- **Spiral plane**: the plane in which the moments rotate, XY, YZ or ZX. The cone axis is the
  normal to that plane. With **Custom**, the cone axis is given directly in the **Custom cone
  axis** field.
- **Cone angle (deg)**: the angle $\theta$ between the moments and the cone axis. 90 is a
  flat spiral, 0 a ferromagnet, and any value in between is a cone, with a uniform
  magnetization along the axis on top of the rotating part.

The line at the bottom of this tab always says what was actually built: the realized
wavevector, the supercell and its number of sites. It is the place to check how far the
snapping moved the wavevector.

![The Spin spiral tab](../img/spinspiral/spinspiral_page.png)

*The Spin spiral tab for a chain with wavevector 0.25 in the XY plane. The line at the bottom
reports a supercell of 4 cells with 4 sites.*

The **Terms in the Hamiltonian** tab has the **Hopping** $t$, the Fermi energy, the **Spiral
exchange** $J$ (0.3 by default), a **Rashba SOC** and an **Intrinsic SOC** of Kane-Mele type. The intrinsic
spin-orbit coupling follows the chirality of the two-hop paths between sites. These paths are
collinear on a chain, and on the triangular lattice every pair of sites is joined by two
paths of opposite chirality that cancel, so this term has no effect on either lattice of this
mode. Rashba coupling is the one that ties the spin to real space here. The terms are
described in [Hamiltonian terms](../reference/terms.md).

## Calculations

The buttons are described in full in [Calculation buttons](../reference/buttons.md). For this
mode they give the following.

- **Show structure** and **Show structure 3D**: the lattice of the supercell.
- **Show spin texture**: the exchange field of the spiral drawn as arrows, as a 3D view or as a
  flat 2D one (**Texture plot mode**), repeated **Texture replicas** times. This is the
  quickest way to check that the spiral you described is the one you got. Note that the
  arrows are the field $J\mathbf{m}_i$ written in the Hamiltonian, in energy units, and not the
  spin of the electrons. For $J>0$ the electrons polarize along $-\mathbf{m}_i$, opposite to
  the arrows.
- **Band structure**: the bands of the supercell, optionally colored by an operator.
  **Number of bands** keeps only that many bands closest to the Fermi energy, with 0
  meaning all of them, which helps once the supercell is large.
- **Density of states**: the total DOS, with the ED, Green or KPM modes and an optional
  operator.
- **LDOS along the spiral**, on the Spiral LDOS tab: the mode's own calculation, described
  next.

The LDOS along the spiral is the local density of states as a colormap, with the position
along the spiral on the horizontal axis and the energy on the vertical one. This is what
STM measures along a line that follows the spiral. Sites at the same position along the
spiral, meaning with the same spiral phase, are averaged together, so one column of the map
is one point along the spiral. Black
dashed lines mark every point where the spiral completes a full turn, so its wavelength can
be read directly from the plot. **Spiral periods to show** sets how many turns are drawn. The
supercell often holds exactly one turn, so the profile is repeated, which is exact, since the
system really is periodic with what one copy covers. **Energy window**, **Number of
energies**, **Smearing** and **Number of k-points** set the energy grid, the broadening and
the k-mesh.

The **Spin projection** dropdown picks what is resolved.

- **None**: the total, charge LDOS.
- **Sx**, **Sy**, **Sz** and **Custom axis**: the LDOS of one fixed spin direction in the
  laboratory frame, what a spin-polarized STM tip with a fixed magnetization measures. For
  Custom axis the direction is read from the **Custom projection axis** field. A
  direction in the spiral plane oscillates with the spiral period, since the local moments
  turn past it, and the cone axis does not.
- **Local moment**: the projection on the moment direction of each site, which follows the
  texture from site to site.

**Subtract the average**, on by default, removes at each energy the average over positions,
so the map shows how the LDOS varies along the spiral. This is almost always what we want,
because the uniform part is just the DOS at that energy, and it is usually much larger than
the modulation the spiral gives on top of it. Without the subtraction the map is dominated
by that uniform part, with the structure hard to see inside it, so we turn it off only to
read absolute LDOS values. Deviations below $10^{-12}$ are set to zero, so
a map that a symmetry forces to be flat comes out flat, and not as rescaled rounding noise.
The signed maps use a diverging colormap centered on zero, and the colormap can be changed in
the plot window.

## Example results

As a reference, we take a chain with **Spiral wavevector** `0.25`, the XY plane, cone angle
90, **Spiral exchange** 0.5 (the default is 0.3) and every other term at zero, and press
**Band structure** with 200 k-points.

![Bands of a chain with a flat spin spiral](../img/spinspiral/chain_bands.png)

*Bands of a chain with a flat spiral of wavevector 1/4 and $J=0.5$, no spin-orbit coupling,
200 k-points. The shaded area marks the energies below the Fermi energy, at zero.*

The supercell has four sites with two spins each, so there are eight bands, the cosine band
$2t\cos k$ of the chain folded four times into the smaller Brillouin zone. Without spin-orbit coupling a
flat spiral is equivalent to a uniform exchange field, since we can rotate the spin axis of
each site to follow its moment. The price is that the two spin bands get shifted in momentum
by $\pm Q/2$, so the spectrum is

$$
E_\pm(k) = 2t\cos k \cos\frac{Q}{2} \pm \sqrt{4t^2 \sin^2 k \,\sin^2\frac{Q}{2} + J^2} ,
$$

with $Q=2\pi/4$ here. This means that where the two shifted bands meet they are split by
exactly $2J=1$, which is what we read at X, with pairs of states at $-1.91t$ and $-0.91t$, and
at $0.91t$ and $1.91t$. The bands reach $\pm 2.12t$, slightly beyond the $\pm 2t$ of the bare
chain, because the exchange pushes the band edges apart. The same rotation also tells us why
the charge does not see the spiral, as we will now see in the LDOS.

Now we add a **Rashba SOC** of 0.3 and look at the LDOS along the spiral, with **Spin
projection** Sx, the default energy window 4 and smearing 0.1, 80 energies (the default is
100), 20 k-points, 3 spiral periods and the average subtracted.

![LDOS along the spiral projected on Sx](../img/spinspiral/spiral_ldos_sx.png)

*LDOS along the spiral projected on $S_x$, for the chain above with Rashba coupling 0.3.
Dashed lines mark every full turn of the spiral, every four sites.*

The map changes sign every two sites and repeats every four, meaning that the $S_x$ resolved
LDOS follows the $x$ component of the local moment as it turns. The modulation is strongest
at the band edges, around $E=\pm 2t$, where the density of states is largest. Between the
dashed lines there is exactly one turn of the spiral, so the wavelength read on the plot is
the four unit cells we asked for.

With **Spin projection** None the map is flat. Without spin-orbit coupling this is exact, and
it is the rotation of the bands above at work: a local spin rotation maps the spiral onto a
uniform field, so the total LDOS is the same on every site. The same argument makes the Local
moment projection flat, since it is the spin along the rotated axis, and we checked that it
comes out flat on the chain without Rashba coupling. On the chain we also found the total
LDOS flat with the Rashba coupling 0.3 of the map above, both for the XY and for the ZX
plane. On the triangular lattice, with wavevector `0.25, 0.0` and the same Rashba coupling,
the total LDOS does modulate along the spiral, several times weaker than the $S_x$ map above.
This charge modulation is what a plain, non-magnetic STM tip can pick up from a spiral.

## What to watch for

The cost is set by the supercell, so by the wavevector and by Max. supercell. On the chain
the supercell grows linearly with the denominator of the wavevector, which is cheap. On the
triangular lattice the two directions grow independently, so a wavevector like
`0.05, 0.05` needs a 20 by 20 supercell with 400 sites, and every k-point then needs the
diagonalization of an 800 by 800 matrix. A calculation that has started cannot be cancelled,
so it is worth checking the report line of the Spin spiral tab before pressing a button.

The k-mesh of the LDOS along the spiral and of the DOS is per periodic direction, so on the
triangular lattice 20 k-points means 400 points. The supercell is already large, so in
practice 10 to 20 points per direction are enough.

The intrinsic SOC field is always shown on this page, even though it has no effect on these
two lattices, as explained above. The operator dropdowns follow the usual rules, for example
the operators of a honeycomb lattice never appear here. Running a calculation and saving its
results work as in the other modes, see [Running a calculation](../running.md) and
[Saving your work](../saving.md).
