# The window

In this page we will now see how the window of Quantum Lattice is organized:
the sidebar and its groups, the tabs of a mode, the status bar, and the
switches that apply to the whole application.

## The sidebar

Quantum Lattice opens one single window. Every kind of system, what we call a
mode, is a page of this window, and we switch between pages from the sidebar
on the left. Switching pages never loses the parameters entered on another
page, so we can keep, for instance, a ribbon and a sheet side by side, each
with its own parameters.

![The home page](img/general/start_shell_home.png)

*The home page, with the sidebar on the left and one button per mode.*

The first entry is **Home**, the page shown at launch, with one button per
mode. Below it the modes are grouped by physical family rather than by
dimension.

- **Multidimensional models** has Islands (0D), Ribbons (1D), Sheets (2D) and
  3D crystals, the general building blocks, one per dimension.
- **Van der Waals** has multilayer graphene, twisted multilayer graphene,
  transition metal dichalcogenides, and huge islands, for flakes too large for
  exact diagonalization.
- **Embedded impurities** has one impurity in an infinite ribbon or sheet,
  computed with Green's functions, so that the host has no finite-size
  effects.
- **Hybrid systems** has a ribbon or a film split into parts with their own
  parameters, for instance a bilayer with a different Hamiltonian in each
  layer.
- **Misc** has Hofstadter butterflies, a heavy fermion Kondo lattice, films and
  spin spirals.
- **Classical models** has a lattice gas and an Ising model, with classical
  occupations or spins and no quantum Hamiltonian.

The [Modes](modes/index.md) part of this guide has one page per mode. The
first time we open a mode in a session, its page shows "Loading" for a moment
while it is built. After that, coming back to it is immediate. The list of
modes scrolls when it does not fit in the window, while the switches at the
bottom of the sidebar stay in place. The button
with three lines at the top of the sidebar collapses it to icons, which leaves
more room for the page.

## The page of a mode

Most modes share the same layout, so once we know one we know almost all of
them. The Sheets page below is a typical example. A few modes organize their
tabs differently, and their own pages in [Modes](modes/index.md) describe
them.

![The Sheets page](img/general/start_window_2d.png)

*The page of the Sheets mode, with the terms on the left and the calculation
tabs on the right.*

- **Terms in the Hamiltonian**, on the left, has one field per term of the
  Hamiltonian, each with its formula. A term at `0.0` is absent, and a field
  away from zero is shown in bold. Modes with interactions split this area into
  **Single particle** and **Many-body interactions**, see
  [Self-consistent mean field](scf.md), and some have a **pyqula code** tab,
  see [The pyqula code tab](pyqula-code.md). In the modes with interactions,
  below the terms, the **Hamiltonian type** chooses between spinless, spinful and Nambu, see
  [Spinless, spinful and Nambu](hamiltonian-type.md). In the same
  modes, the switch **Include mean field (SCF)** below it turns the
  self-consistent mean field on and off, and the label next to it reads
  "SCF: off" or "SCF: on".
- **The calculation tabs**, on the top right, have one tab per kind of
  result: Structure, Bands, DOS, LDOS, FS (the Fermi surface), QPI,
  Topology, Magnetism, Sweep and others. Each tab has its button and the
  options of that calculation, such as the energy window, the number of
  k-points or the operator. Most buttons show the formula of what they
  compute. When the tabs do not fit, the arrows at the right end of the tab
  bar scroll through them.
- **Geometry** and **Modify geometry**, on the bottom right, choose the lattice
  and its size, and remove atoms by hand, see [Geometry](geometry.md).
- **Save results** and **Load results**, at the bottom, keep the results of a
  session, see [Saving your work](saving.md).

Hovering over a field, a formula or a button shows a short tooltip with its
physical meaning, which is the quickest way to check what a field does. A
field that does not contain a valid number gives a warning, "Invalid value",
and the field is reset to a default value, which the calculation then uses.

## The status bar and the progress

Pressing a button starts the calculation in the background, and the status
bar at the bottom of the page shows "Computing..." with a moving progress
bar. The window stays responsive in the meantime, so we can look at other
tabs or other modes. When the calculation is done, the progress bar
disappears and the result opens in its own plot window. A calculation can
also fail, for instance on a combination of parameters that pyqula rejects.
In that case an error message "Calculation failed" appears at the top of the
window with the reason. It appears even when the application was launched
from a desktop icon with no terminal.

## One calculation at a time

Only one calculation runs at a time in the whole application, regardless of
which page started it. Pressing a second button while one is running gives
the message "Please wait", and nothing starts. We wait until the progress bar
disappears and press the button again. For the same reason, a mode opened for
the first time while a calculation runs shows "Waiting for the current
calculation to finish..." and is built as soon as it finishes.

The button **Cancel calculation** at the bottom of the sidebar stops a
running calculation, for the calculations that support it. In practice, this
is so far the **Solve SCF** button of the Ribbons mode. A cancelled
calculation gives the message "Cancelled" instead of an error, and it leaves
no partial result behind, so the next one starts clean.
When nothing that can be cancelled is running, the button only shows "Nothing
to cancel". A calculation that cannot be cancelled has to run to its end, or
the application has to be closed.

## The switches of the whole application

Four controls at the bottom of the sidebar act on every mode at once, next to the **Cancel calculation** button described above.

- **Dark interface** switches the window between a dark and a light theme. It
  applies immediately, formulas included.
- **Dark plots** chooses the style of the plot windows, dark or light. It
  applies to the next plot we open, so a light style is the one to choose for
  figures meant for a paper or for slides.
- **Parallel execution** chooses between one CPU core, the default, and all
  the cores of the machine. Parallel runs are faster for heavy calculations,
  such as a dense k-mesh or a large geometry. On a shared machine it is better
  to leave it off, since it takes every core. It applies to the next
  calculation, with no restart.
- **Update Quantum Lattice** downloads the latest version and restarts the
  application, see [Installation](install.md).
