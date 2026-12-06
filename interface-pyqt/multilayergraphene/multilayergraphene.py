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

from interfacetk import scfterms
scfterms.build(qtwrap) # build the Density-density/Spin-spin mean field tabs (with formulas)

from interfacetk.qh_interface import * # import all the libraries needed
from interfacetk import common 
common.initialize(qtwrap) # initilizations
qtwrap.set_combobox("dos_operator",common.OPERATOR_LIST)
qtwrap.set_combobox("sweep_parameter",common.SWEEP_PARAMETERS) # see common.SWEEP_PARAMETERS

from interfacetk import interfacetk
modify_geometry = lambda x: interfacetk.modify_geometry(x,qtwrap)
select_atoms_removal = lambda: common.select_atoms_removal(get_geometry,script="ql-remove-atoms-geometry-3d")
pickup_hamiltonian = lambda: common.pickup_hamiltonian(qtwrap,initialize,do_scf=True,solve=solve_scf)




# set the different possible multilayers

cs = specialgeometry.multilayer_codes(n=4)
qtwrap.set_combobox("lattice",cs=cs)

# note: this mode's "lattice" combobox holds a layer-stacking code (e.g.
# "ABA"), not a lattice-family name like other modes' - the geometry is
# always honeycomb-derived regardless of which stacking is picked, so the
# classifier below is a constant rather than reading that combobox.
from interfacetk import hamiltoniantype
from interfacetk import latticeterms
# across: one layer per letter of the stacking code; Surface needs two
# layers and Bulk three, since pyqula's bulk of a bilayer is empty
latticeterms.connect(qtwrap,lambda: "Honeycomb",dimensionality=2,
    across=lambda: len(getbox("lattice")))


STACKING_OFFSETS = {"A": -1, "B": 0, "C": 1}

def get_geometry(modify=True):
  """ Create a 0d island"""
  lattice = getbox("lattice") # get the option
  ns = [] # empt list
  for il in lattice:
      if il in STACKING_OFFSETS: ns.append(STACKING_OFFSETS[il])
      else: print("Error",il)
  g = specialgeometry.multilayer_graphene(l=ns)
  nsuper = int(get("nsuper"))
  g = g.supercell(nsuper)
  if modify: g = modify_geometry(g) # modify the geometry
  return g
















def initialize():
  """ Initialize the calculation"""
  g = get_geometry() # get the geometry
  ti = get("interlayer")
  has_spin = hamiltoniantype.wants_spin(qtwrap)
  h = g.get_hamiltonian(has_spin=has_spin,tij=specialhopping.multilayer(ti=ti))
  if has_spin: # see hamiltoniantype.py's docstring - these unconditionally
    # call turn_spinful() themselves, so they must be skipped outright for
    # "Spinless" rather than called with a zero-ish value
    h.add_zeeman(qtwrap.get_array("exchange")) # Zeeman fields
    if abs(get("rashba")) > 0.0: h.add_rashba(get("rashba"))  # Rashba field
    latticeterms.add_staggered_term(h,"mAF",get("mAF"),"Honeycomb")  # AF order
    if abs(get("kanemele"))>0.0:  h.add_kane_mele(get("kanemele")) # intrinsic SOC
    if abs(get("antikanemele"))>0.0:  h.add_anti_kane_mele(get("antikanemele"))
  latticeterms.add_staggered_term(h,"mAB",get("mAB"),"Honeycomb")  # sublattice imbalance
  h.add_crystal_field(qtwrap.get("crystalfield"))
  h.shift_fermi(get("fermi")) # shift fermi energy
  h.shift_fermi(lambda r: get("interlayer_bias")*r[2]) # interlayer bias
  if abs(get("haldane"))>0.0:  h.add_haldane(get("haldane")) # intrinsic SOC
  if abs(get("antihaldane"))>0.0:  h.add_antihaldane(get("antihaldane"))
  if abs(get("inplaneb"))>0.0:
      h.add_inplane_bfield(b=get("inplaneb"),phi=get("inplaneb_phi"))
  if hamiltoniantype.wants_nambu(qtwrap):
      h.setup_nambu_spinor() # establish the BdG structure even if swave is left at zero
      if abs(get("swave"))>0.0:  h.add_swave(get("swave"))
#  h.add_peierls(get("peierls")) # shift fermi energy

  return h


def show_dos(silent=False):
  h = pickup_hamiltonian() # get hamiltonian
  common.get_dos(h,qtwrap,silent=silent)












def show_structure():
  """Show the lattice of the system"""
  common.show_structure(qtwrap,get_geometry,script="ql-structure --color True --colorcol 2")



def solve_scf():
  """Perform a selfconsistent calculation"""
  h = initialize() # initialize the Hamiltonian
  common.solve_scf(h,qtwrap)



def show_magnetism():
  """Show the magnetism of the system"""
  h = pickup_hamiltonian() # get the Hamiltonian
  common.show_exchange(h,qtwrap)




def show_structure_3d():
  """Show the lattice of the system"""
  common.show_structure_3d(qtwrap,get_geometry)



def show_interactive_ldos():
  h = pickup_hamiltonian()  # get the hamiltonian
  common.get_interactive_ldos(h,qtwrap)



def modify_exchange_component(i,p):
    """Set component i (0=x,1=y,2=z) of the "exchange" array field,
    leaving the other two components untouched - the sweep feature still
    lets Jx/Jy/Jz be swept independently even though they now share one
    array widget instead of three scalar ones."""
    v = qtwrap.get_array("exchange")
    v[i] = p
    qtwrap.modify("exchange",qtwrap.array2string(v))


def sweep_parameter():
    """Perform a sweep in a parameter"""
    pname = getbox("sweep_parameter") # get the parameter
    ps = np.linspace(get("sweep_initial"),get("sweep_final"),
               int(get("sweep_steps"))) # parameters
    def modify(p): # function to change the parameter
        if pname=="Sublattice imbalance": qtwrap.modify("mAB",p)
        elif pname=="Antiferromagnetism": qtwrap.modify("mAF",p)
        elif pname=="Kane-Mele": qtwrap.modify("kanemele",p)
        elif pname=="Jx": modify_exchange_component(0,p)
        elif pname=="Jy": modify_exchange_component(1,p)
        elif pname=="Jz": modify_exchange_component(2,p)
        elif pname=="Rashba": qtwrap.modify("rashba",p)
        elif pname=="Haldane": qtwrap.modify("haldane",p)
        elif pname=="Anti-Haldane": qtwrap.modify("antihaldane",p)
        elif pname=="s-wave pairing": qtwrap.modify("swave",p)
        elif pname=="Fermi": qtwrap.modify("fermi",p)
        else: raise # not implemented
    cname = getbox("sweep_task") # type of computation
    out = [] # empty list
    for p in ps: # loop over the values
        modify(p) # modify the Hamiltonian
        h = pickup_hamiltonian() # get hamiltonian
        if cname=="DOS": 
            show_dos(silent=True) # compute DOS
            m = np.genfromtxt("DOS.OUT").transpose() # get dos
            es,ds = m[0],m[1]
            for (e,d) in zip(es,ds): # loop over energies
                out.append([p,e,d])
        elif cname=="Indirect gap": # compute the gap
            g = h.get_gap() # compute Gap
            out.append([p,g]) # store result
        elif cname=="Chern number": # compute the gap
            c = h.get_chern(nk=int(np.sqrt(get("topology_nk"))))
            out.append([p,c]) # store result
        elif cname=="Eigenvalues": # store the band eigenvalues
            (ks,es) = h.get_bands() # compute eigenvalues
            for e in es: out.append([p,e]) # store
        else: raise
    np.savetxt("SWEEP.OUT",np.matrix(out)) # store result
    if cname=="DOS":
        execute_script("ql-sweep-dos SWEEP.OUT") # remove the file
    elif cname=="Indirect gap":
        execute_script("ql-indirect-gap SWEEP.OUT") # remove the file
    elif cname=="Chern number":
        execute_script("ql-chern-evolution SWEEP.OUT") # remove the file
    elif cname=="Eigenvalues":
        execute_script("ql-sweep-eigenvalues SWEEP.OUT") # remove the file
    else:
        execute_script("ql-indirect-gap SWEEP.OUT") # remove the file
    






# create signals: STANDARD_HANDLERS covers the plain "pickup_hamiltonian
# + common.get_X" buttons automatically; only the buttons with mode-specific
# behavior need to be listed explicitly here (save_results/load_results are
# wired automatically by common.finalize_page())
signals = common.wire_standard_signals(qtwrap,pickup_hamiltonian,extra={
  "solve_scf": solve_scf,  # initialize and run
  "show_structure": show_structure,  # show bandstructure
  "show_dos": show_dos,  # also used by sweep_parameter
  "show_magnetism": show_magnetism,  # show magnetism
  "compute_sweep": sweep_parameter,
  "show_structure_3d": show_structure_3d,
  "select_atoms_removal": select_atoms_removal,
  "show_interactive_ldos": show_interactive_ldos,
})

inipath = os.getcwd() # get the initial directory, before common.finalize_page()'s create_folder() chdirs away
common.finalize_page(qtwrap,window,signals,inipath)

if __name__ == "__main__":
    window.run() # show this page as its own standalone window and block

