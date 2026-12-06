# Geometry

In this page we will see how the atomic positions are built, before any
Hamiltonian is put on them. Every term of the Hamiltonian and every result
lives on these positions, so the geometry is the first choice of a
calculation.

## The lattice and the supercell

The simplest geometry is the unit cell of a lattice, repeated periodically.
The **Geometry** tab picks it with two fields. **Type of lattice** chooses
the family, and with it the number of sites per cell and the coordination
number. **Supercell** repeats the unit cell a number of times in each
periodic direction, and the calculation then runs on the larger cell.

![The Geometry tab of the Sheets mode, next to the Structure tab](img/general/wf_geometry_tab.png)

*The Geometry tab of the Sheets mode, with the Honeycomb lattice and a supercell of 1.*

In the Sheets mode the lattices are Honeycomb, Honeycomb with 4 or 6 sites
per cell, Square, Single square, Kagome, Lieb, Triangular and Triangular
tripartite. The other modes offer their own lists, for example chains and
ribbons in the Ribbons mode and Cubic, Diamond, Pyrochlore and Hyperhoneycomb
in the 3D crystals mode. Islands and ribbons also have size and shape fields,
such as the ribbon width or the number of sides of the polygon that cuts out
an island.

Note that a larger supercell does not change the physics of a clean crystal.
It folds the bands into a smaller Brillouin zone, so a band structure shows
more bands. The cost of every calculation grows with the number of sites.
You need a supercell when the system has a pattern larger than one unit
cell. Examples are a vacancy, an impurity or a magnetic order with a longer
period.

The lattice also decides which terms exist. Haldane, Kane-Mele and their
"anti" versions need a honeycomb-derived lattice, and the sublattice
imbalance and the antiferromagnetic term need a lattice with sublattices.
Changing the lattice shows and hides these fields at once, see
[Spinless, spinful and Nambu](hamiltonian-type.md) for the full rules.
Note that in Islands, Sheets, Huge islands and the two single-impurity
modes a Haldane, anti-Haldane, Kane-Mele or anti-Kane-Mele value typed on a
honeycomb lattice stays in its hidden field and still enters the calculation
on Kagome or Lieb, so set it to zero before you change the lattice.

## Modifying the geometry

The **Modify geometry** tab changes the geometry after it is built. It has
two switches and one button.

- **Remove single bonds**: removes every atom with one first neighbor or
  none, and repeats this until none is left. On by default. Dangling atoms of this
  kind give states pinned at zero energy, so in most cases we want them out.
- **Remove selected atoms**: removes the atoms chosen with the picker below.
  Off by default, so a selection only acts once this is checked.
- **Select atoms to remove**: opens the picker on the geometry, without any
  previous removal applied.

![The Modify geometry tab of the Sheets mode](img/general/wf_modify_geometry.png)

*The Modify geometry tab, with Remove single bonds on and no atoms selected.*

The picker is a plot of the sites. A click on an atom marks it in red, and a
second click unmarks it. Dragging the mouse around an area marks every atom
inside it. The selection is kept at every click, so there is no confirm
button: when the red sites are the ones you want, close the window. If you
use the zoom or pan tool of the plot toolbar, press **Selection mode** in the
same toolbar to go back to clicking atoms.

The way we do this is by removing the atoms from the geometry, together with
all their hoppings. This is how we carve a vacancy, a notch at the edge of an
island or a hole in a sheet. The selection stays for the rest of the session.
It is applied again every time the Hamiltonian is rebuilt, so changing an
unrelated term does not undo it. The selection refers to the atoms of the
Geometry tab. After changing the lattice or the supercell it points to other
atoms, so it is better to pick it again.

## Looking at the structure

Before any calculation it is worth looking at the sites, since a wrong
lattice or a removed atom in the wrong place changes every result. The
**Structure** tab plots the geometry that the calculation will use, with
every modification applied.

![The Structure tab of the Sheets mode](img/general/wf_structure_tab.png)

*The Structure tab of the Sheets mode, with a plot supercell of 5 and the two structure buttons.*

- **Show structure**: a flat plot of the sites and their bonds, with the
  unit cell drawn on top.
- **Show structure 3D**: an interactive three-dimensional view of the sites
  and bonds, useful for films, multilayers and 3D crystals.
- **Supercell**: how many times the cell is repeated in the plot only. It
  does not change the calculation, so we can look at a large piece of the
  lattice without paying for it.

The 3D view needs a working OpenGL graphics stack. If it opens nothing, see
[Running a calculation](running.md) for where its log is written.
