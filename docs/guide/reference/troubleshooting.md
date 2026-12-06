# Troubleshooting

In the following we list the messages the app gives when it refuses a calculation, what each one means, and what to change.

Every failure appears as a message bar at the top of the window, also when the app was started from the desktop icon with no terminal. The text of each message is quoted below as the app shows it, so you can search this page for it.

## Running and waiting

- **"Please wait".** Only one calculation runs at a time in the whole app, also across different pages. A second click is refused while the first one runs. Wait for the progress bar in the status bar to stop, then click again.
- **"Nothing to cancel".** The Cancel calculation button at the bottom of the sidebar stops only the calculations that support it, at present the Solve SCF button of the Ribbons mode. For any other calculation, and when nothing runs, it gives this message and does nothing.
- **"Cancelled".** A cancelled calculation leaves no partial result behind, so the next calculation starts clean. The same message appears when you close a save or load dialog without choosing.
- **"Calculation failed".** The message shows the last line of the error. In practice the cause is a parameter combination that pyqula rejects, for instance an empty geometry after removing too many atoms. Check the values you changed last.
- **"Failed to load" a mode.** The page of that mode could not be built. The message shows the reason, and the other modes keep working.
- **A button does nothing.** Look at the status bar first: a calculation started on another page may still be running.

## Values in the fields

- **"Invalid value".** A field holds text that is not a valid number for it. The app uses the default value of the field instead and says which value it used, so correct the field and run again.
- **"Filling must be strictly between 0 and 1".** The lattice gas swaps an occupied and an empty site at every step, so it needs at least one of each. Use a filling such as 0.5.
- **"Initial magnetization must be between -1 and 1".** In the Ising model the initial magnetization is the average spin, so it lies between -1 and 1.

## The k-mesh

- **"The number of k-points ... is per direction".** The number of k-points of a DOS or of a site DOS is per direction, so the mesh has that number to the power of the dimension. As a reference, 100 per direction is $10^4$ k-points in 2D and $10^6$ in 3D. The app refuses a mesh above $10^6$ points, meaning at most 1000 per direction in 2D and 100 in 3D, and the message suggests a value that fits. In practice 20 to 30 per direction is enough in 3D. The Green mode of the DOS does not use this mesh and is not checked.

## Terms and lattices

- **"... needs the electron spin, and this Hamiltonian is spinless".** The magnetization and the spin excitations need spin. Choose Spinful or Nambu as the Hamiltonian type. For a Spinless Hamiltonian the app also disables these buttons, see [Spinless, spinful and Nambu](../hamiltonian-type.md).
- **"... needs a lattice with ..., and the selected lattice ... has ...".** The sublattice imbalance and the antiferromagnetism stagger a value between two sublattices, so they need a lattice that has them. Set the term to 0, or choose a lattice with two sublattices, such as a honeycomb one. These fields are hidden on lattices without sublattices, so this message only appears when such a geometry is reached another way.
- **A term field is missing.** Fields are hidden where the term has no meaning: the Haldane and Kane-Mele type terms outside the honeycomb lattices, the staggered terms on lattices without sublattices, the spin terms for Spinless, and the pairing terms unless Nambu is selected. The rules for each term are in [Hamiltonian terms](terms.md). Note that a hidden Haldane or Kane-Mele type field keeps its value and the app still adds it, so on Kagome or Lieb a value typed on a honeycomb lattice changes the result, while the pyqula code tab leaves it out. Set it to 0 before you change the lattice.
- **A Kane-Mele term changes nothing.** Its amplitude follows the chirality of the two-hop path between sites. It vanishes exactly on a lattice whose paths are collinear, such as a chain, or come in pairs of opposite chirality, such as the triangular lattice.

## Topology and spectra

- **"The Z2 invariant needs a gap at the Fermi level".** The number of occupied bands changes from one k-point to another, so the system is a metal at this Fermi energy. Move the Fermi energy into a gap, or open a gap first.
- **"The embedding's Green's function is singular at this energy".** In the single-impurity modes the energy sits too close to a pole of the host. Raise the smearing. It is the only parameter of the embedding you can change, since the app chooses the k-integration of the host by itself.
- **"The spiral wavevector is zero".** The LDOS along the spiral needs a spiral direction. Set a nonzero spiral wavevector.
- **"The spiral phases do not fall on a regular grid".** The LDOS along the spiral cannot be resolved on this lattice and wavevector.
- **"Structural relaxation needs the 'jax' package".** The relaxation of twisted graphene uses the optional package jax. Install it with `pip install jax`, or switch off the relaxation.

## Self-consistent mean field

- **"SCF not converged".** The loop stopped at its maximum number of iterations, and the results use its last iteration. The message stays until you close it. Raise Max iterations, lower Mixing, or try a different Initialization, see [Self-consistent mean field](../scf.md). When the message instead quotes pyqula's reason, for instance the chemical potential of a paired state or occupations at zero temperature, more iterations do not help: what holds the loop is the setup itself, and the reason says what to change.
- **An SCF result looks old.** Any change to a field of the Hamiltonian, and any atom removal, marks the stored mean-field solution as outdated, so the next calculation solves it again. Press Solve SCF to force a new solution.

## Saving and loading

- **"... already exists here and is not a folder".** Results are saved as a folder, and the name you chose belongs to a file in the folder the app was started from. Pick a different name.
- **"Nothing to load".** No saved results were found. Results are saved inside the folder the app was started from, so start the app from the same folder to load them, see [Saving your work](../saving.md).
- **Comparing two parameter sets.** Save the results under a different name before each change, and load the one you want back later.

## Plots

- **The 3D views open nothing.** Show structure 3D and the 3D spin texture are the only views that need a working OpenGL stack, while every other plot uses matplotlib. There are two common causes. Either the optional package PyVista is not installed, which `python install.py` fixes, or the Python distribution ships a library that conflicts with the graphics driver, which the app works around by itself. In both cases the plotting script writes a log file next to its results, and that log says why nothing opened.
- **A calculation is not in the app.** The pyqula library can do more than the interface offers. Its own [user guide](https://joselado.github.io/pyqula/) says what is available, and the [pyqula code](../pyqula-code.md) tab gives a script to start from.

## Updating

- **"Already up to date".** The Update Quantum Lattice entry at the bottom of the sidebar found no newer version, so nothing changed.
- **"Update failed".** The message gives the reason. "Could not reach GitHub" means there is no network connection to the source. A "git pull" message means the local copy has changes of its own or asks for credentials, so the update has to be done by hand from a terminal. The update changes the app itself and restarts it, so save your results before you start it.
