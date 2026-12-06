#!/usr/bin/env python3

from __future__ import print_function

import sys
import os

# main path
qlroot = os.path.dirname(os.path.realpath(__file__))+"/../.."
sys.path.append(qlroot+"/pysrc/") # python libraries


from interfacetk import qtwrap # import the library with simple wrappaers to qt4
get = qtwrap.get  # get the value of a certain variable
getbox = qtwrap.getbox  # get the value of a certain variable
window = qtwrap.new_page(os.path.dirname(os.path.realpath(__file__))) # this mode's page



from interfacetk.qlinterface import * # import all the libraries needed
from interfacetk import common # common routines for all the geometries

#common.initialize(qtwrap) # do several common initializations

from interfacetk import interfacetk
modify_geometry = lambda x: interfacetk.modify_geometry(x,qtwrap)
select_atoms_removal = lambda: common.select_atoms_removal(get_geometry)
pickup_hamiltonian = lambda: common.pickup_hamiltonian(qtwrap,initialize)

qtwrap.set_combobox("dos_operator",common.OPERATOR_LIST)

# filters dos_operator only (restrict_widgets=False: the rules were not
# written with this page's Kondo-lattice fields in mind); its other operator
# menus are its own dispersive_electrons/kondo_sites lists, which no rule
# touches. The Hamiltonian is always spinful and never Nambu.
from interfacetk import latticeterms
# across=2: the Hamiltonian always puts the conduction electrons and the
# localized ones on two layers (z=-0.5 and 0.5), whatever the lattice, so
# Surface is offered and Bulk is not, since pyqula's bulk of two layers is empty
latticeterms.connect(qtwrap,lambda: getbox("lattice"),dimensionality=2,
    restrict_widgets=False,across=2)


LATTICES = {
  "Honeycomb": geometry.honeycomb_lattice,
  "Honeycomb 4 sites": geometry.honeycomb_lattice_square_cell,
  "Square": geometry.square_lattice,
  "Single square": geometry.single_square_lattice,
  "Kagome": geometry.kagome_lattice,
  "Lieb": geometry.lieb_lattice,
  "Triangular": geometry.triangular_lattice,
  "Triangular tripartite": lambda: geometry.triangular_lattice(n=3),
  "Honeycomb 6 sites": lambda: geometry.honeycomb_lattice(n=3),
}

def get_geometry(modify=True):
  """ Create a 0d island"""
  lattice_name = getbox("lattice") # get the option
  g = LATTICES[lattice_name]() # call the geometry
  nsuper = int(get("nsuper"))
  g = g.supercell(nsuper)
  if modify: g = modify_geometry(g) # modify the geometry
  return g








def initialize():
  """ Initialize the calculation"""
  g = get_geometry() # get the geometry
  return generate_hamiltonian(qtwrap,g=g) # return Hamiltonian



def generate_hamiltonian(window,g=None):
    """Generate the Hamiltonian taking as input the geometry"""
    if g is None: raise
    get = window.get # function
    get_array = window.get_array # function
    h = g.get_hamiltonian(has_spin=True,tij=get_array("hoppings"))
    h.shift_fermi(get("fermi")) # shift fermi energy
    from pyqula.specialhamiltonian import H2HFH
    h = H2HFH(h,JK=get("kondo"),J=get("exchange")) # generate HF Hamiltonian
    h.turn_dense()
    return h



def show_structure():
  """Show the lattice of the system"""
  common.show_structure(qtwrap,get_geometry)



def show_structure_3d():
  """Show the lattice of the system"""
  common.show_structure_3d(qtwrap,get_geometry)



inipath = os.getcwd() # get the initial directory, before common.finalize_page()'s create_folder() chdirs away

# create signals: STANDARD_HANDLERS covers the plain "pickup_hamiltonian
# + common.get_X" buttons automatically; only the buttons with mode-specific
# behavior need to be listed explicitly here (save_results/load_results are
# wired automatically by common.finalize_page())
signals = common.wire_standard_signals(qtwrap,pickup_hamiltonian,extra={
  "show_structure": show_structure,  # show bandstructure
  "show_structure_3d": show_structure_3d,
  "select_atoms_removal": select_atoms_removal,
})

# the "exchange" field is the hopping J of the localized band (pyqula's
# H2HFH(J=...)), not a Zeeman field: it takes the kexchange formula, which
# Designer already placed next to it, and the kexchange tooltip
common.finalize_page(qtwrap,window,signals,inipath,robust=False,
                     formula_aliases={"exchange":"kexchange"})

if __name__ == "__main__":
    window.run() # show this page as its own standalone window and block

