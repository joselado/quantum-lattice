#!/usr/bin/env python3
"""Hamiltonian building and button handlers for the huge_0d mode.

Split out of huge_0d.py; see islandbuild.py for the geometry/island
construction half. Every function takes qtwrap explicitly rather than
relying on module-level globals, matching pysrc/interfacetk/common.py.
"""
from pyqula import hamiltonians, kpm, dos, ldos, sculpt
from interfacetk.qlinterface import execute_script
from interfacetk import latticeterms
import numpy as np
import glob
import os
import shutil
import subprocess
import sys
import time

import islandbuild


def remove_files(pattern):
  """Remove every file of the scratch folder that matches the pattern"""
  for name in glob.glob(pattern): os.remove(name)


def open_file(path):
  """Open a file with the default application of the system, without
  waiting for it"""
  if sys.platform=="win32": os.startfile(path)
  else:
    opener = "open" if sys.platform=="darwin" else "xdg-open"
    try: subprocess.Popen([opener,path])
    except OSError: print("Could not open",path) # no such command here


def load_hamiltonian():
  h = hamiltonians.load() # load the Hamiltonian
  return h


def get_numbers(qtwrap,name):
  """Get the values of a certain variable"""
  ats = qtwrap.get(name,string=True)
  ats = ats.replace(","," ") # substitute comma by space
  ats = ats.split() # separte bu commas
  ats = [int(float(a)) for a in ats] # convert to int
  return ats


def initialize(qtwrap):
  """ Initialize the calculation"""
  get = qtwrap.get
  t0 = time.perf_counter()
  remove_files("SELECTED_ATOMS.INFO") # remove the file for the DOS
  remove_files("LINE_ATOMS.INFO") # remove the file for the path DOS -
                                   # a stale pick from a previous, possibly
                                   # differently-sized island must not be
                                   # silently reused on rebuild
  g = islandbuild.get_geometry0d(qtwrap) # get the geometry
  h = hamiltonians.hamiltonian(g) # get the hamiltonian
  # this mode is spinless by construction - the islands it builds are far
  # too large for a spinful (2x) Hamiltonian to be diagonalized
  h.has_spin = False # spin treatment
  h.is_sparse = True
  h.first_neighbors()  # first neighbor hopping
  latticeterms.add_staggered_term(h,"mAB",get("mAB"),qtwrap.getbox("lattice"))  # sublattice imbalance
  h.add_peierls(get("peierls")) # add magnetic field
  h.add_crystal_field(get("crystalfield")) # add magnetic field
  latticeterms.add_lattice_term(h,"haldane",get("haldane"),qtwrap.getbox("lattice")) # add Haldane coupling
  if get("edge_potential")!=0.0: # if there is edge potential
    edgesites = islandbuild.edge_atoms(h.geometry) # get the edge atoms
    h.shift_fermi(get("edge_potential")*edgesites) # add onsites
  print("Time spent in creating the Hamiltonian =",time.perf_counter() - t0)
  h.geometry.write()
  h.save() # save the Hamiltonian


def kpm_scale(h):
  """The energy the Hamiltonian is divided by before the Chebyshev (KPM)
  expansion, which needs every eigenvalue inside [-1,1]. The Gershgorin
  bound, the largest row sum of |H_ij|, is never below the largest
  eigenvalue in modulus, so 1.1 times it always fits the spectrum. A fixed
  6 did not: a triangular island reaches 5.8, and with a crystal field or
  an onsite energy of 1 it went past 6 and the DOS diverged with no
  warning. For a honeycomb island it is about 3.3, so the same number of
  polynomials also resolves the energy twice as finely."""
  bound = float(abs(h.intra).sum(axis=1).max())
  return 1.1*max(bound,1e-6)


def show_ldos(qtwrap):
  get,modify = qtwrap.get,qtwrap.modify
  h = load_hamiltonian() # get the hmiltonian
  points = int(get("LDOS_polynomials")) # number of polynomials
  scale = kpm_scale(h)
  h.intra = h.intra/scale # normalize
  # make the update of the atoms number if SELECTED_ATOMS file exist
  if os.path.isfile("SELECTED_ATOMS.INFO"):
    ind_atoms = open("SELECTED_ATOMS.INFO").read().replace("\n",", ")
    modify("LDOS_num_atom",ind_atoms)
  # now continue in the usual way
  atoms = get_numbers(qtwrap,"LDOS_num_atom")
  ecut = min(abs(get("energy_cutoff_local_dos"))/scale,0.98) # inside [-1,1]
  remove_files("LDOS_*") # remove
  for iatom in atoms: # loop over atoms
    if h.has_spin: iatom = iatom*2 # if spinful
    x = np.linspace(-ecut,ecut,int(get("num_ene_ldos")),endpoint=True) # energies
    mus = kpm.get_moments_ij(h.intra,n=points,i=iatom,j=iatom) # calculate moments
    y = kpm.generate_profile(mus,x) # calculate DOS
    x,y = x*scale,y/scale # renormalize
    y = dos.convolve(x,y,delta=get("smearing_local_dos")) # add broadening
    dos.write_dos(x,y) # write dos in file
    fname = "LDOS_"+str(iatom)+".OUT" # name of the file
    os.replace("DOS.OUT",fname) # save the file
  execute_script("ql-several-ldos ")


def show_full_spectrum():
  h = load_hamiltonian() # get the hmiltonian
  nmax = 10000
  if h.intra.shape[0]<nmax:
    h.get_bands()
    execute_script("ql-bands --dim 0")
  else:
    print("Too large Hamiltonian ",nmax)


def show_dos(qtwrap):
  get = qtwrap.get
  h = load_hamiltonian() # get the hmiltonian
  points = int(get("DOS_polynomials")) # number of polynomials
  scale = kpm_scale(h)
  x = np.linspace(-1/1.1,1/1.1,int(get("num_ene_dos"))) # the whole bound
  h.intra = h.intra/scale # normalize
  ntries = int(get("DOS_iterations"))
  t0 = time.perf_counter() # initial time
  mus = kpm.random_trace(h.intra,n=points,ntries=ntries) # calculate moments
  y = kpm.generate_profile(mus,x) # calculate DOS
  x,y = x*scale,y/scale # renormalize
  y = dos.convolve(x,y,delta=get("smearing_dos")) # add broadening
  dos.write_dos(x,y) # write dos in file
  execute_script("ql-dos")
  print("Time spent in Kernel PM DOS calculation =",time.perf_counter() - t0)


def show_spatial_dos(qtwrap):
  get,getbox = qtwrap.get,qtwrap.getbox
  t0 = time.perf_counter()
  h = load_hamiltonian() # get the hamiltonian
  mode_stm = getbox("mode_stm") # get the way the images will be calculated
  delta = get("smearing_spatial_DOS")
  def shot_dos(energy):
    if mode_stm == "Full": # matrix inversion
      ldos.ldos0d(h,e = energy,
                     delta = delta)
    elif mode_stm == "Eigen": # Using Arnoldi
      ldos.ldos0d_wf(h,e = energy,
                     delta = delta,
                     num_wf = int(get("nwaves_dos")),
                     robust=True) # pyqula's own Krylov solve sets the tolerance
  mode_dosmap = getbox("mode_dosmap") # one shot or video
  if mode_dosmap=="Single shot":
    energy = get("energy_spatial_DOS") # one shot
    shot_dos(energy) # calculate
    print("Time spent in STM calculation =",time.perf_counter() - t0)
    execute_script("ql-fast-ldos LDOS.OUT  ") # using matplotlib
  if mode_dosmap=="Movie": # do a sweep
    energies = np.linspace(get("mine_movie"),get("maxe_movie"),
                               int(get("stepse_movie")))
    remove_files("ENERGY_*") # frames of a previous movie
    names = [] # data file of each frame
    for energy in energies:
      print("Calculating",energy)
      shot_dos(energy) # calculate
      names.append("ENERGY_"+'{0:.8f}'.format(energy)+"_LDOS.OUT")
      os.replace("LDOS.OUT",names[-1]) # save the data
    with open("FRAMES.OUT","w") as fof: # images, which the script saves
      for name in names: fof.write(name+".png\n")
    # one process draws every frame (one per frame started a hundred at
    # once), and it has to finish before its last image can be opened
    execute_script("ql-silent-ldos "+" ".join(names),background=False)
    open_file(names[-1]+".png") # open the last image


def show_potential(qtwrap):
  g = islandbuild.get_geometry0d(qtwrap) # get the geometry
  islandbuild.edge_atoms(g)
  execute_script("ql-absolute-potential EDGE.OUT  ")


def show_lattice(qtwrap):
  """Show the lattice of the system"""
  g = islandbuild.get_geometry0d(qtwrap) # get the geometry
  g.write()
  print("Structure has been created")
  execute_script("ql-fast-structure  ")


def calculate_path_dos(qtwrap):
  """Calculate all the DOS in a path"""
  get,modify = qtwrap.get,qtwrap.modify
  # if select_path_atoms() below was used to draw a line with the mouse
  # since the last calculation, pick up its result instead of whatever
  # was last typed into initial_atom/final_atom - same "launch an async
  # picker script, read its output file back on the next click" pattern
  # as show_ldos()'s SELECTED_ATOMS.INFO / 0d.py's
  # SELECTED_SINGLE_ATOM.INFO handling.
  if os.path.isfile("LINE_ATOMS.INFO"):
    picked = open("LINE_ATOMS.INFO").read().split()
    if len(picked)==2:
      modify("initial_atom",picked[0])
      modify("final_atom",picked[1])
  i0 = int(get("initial_atom"))
  i1 = int(get("final_atom"))
  h = load_hamiltonian() # get the hamiltonian
  r0 = h.geometry.r[i0] # initial point
  r1 = h.geometry.r[i1] # final point
  # now do something dangerous, rotate the geometry to check which
  # atoms to accept
  print("Initial position",r0)
  print("Final position",r1)
  print("Created new rotated geometry")
  gtmp = h.geometry.copy() # copy geometry
  gtmp.shift(r0) # shift the geometry
  gtmp = sculpt.rotate_a2b(gtmp,r1-r0,np.array([1.,0.,0.]))
  # new positions
  r0 = gtmp.r[i0]
  r1 = gtmp.r[i1]
  dr = r1 - r0 # vector between both points
  dy = np.abs(get("width_path")) # width accepted
  dx = np.sqrt(dr.dot(dr))+0.1
  print("Initial ROTATED position",r0)
  print("Final ROTATED position",r1)
  # and every coordinate
  x1,y1 = r0[0],r0[1]
  x2,y2 = r1[0],r1[1]
  ym = (y1+y2)/2. # average y
  def fun(r):
    """Function that decides which atoms to calculate"""
    x0 = r[0]
    y0 = r[1]
    if (x1-dy)<x0<(x2+dy) and np.abs(y0-ym)<dy: return True
    else: return False
  inds = sculpt.intersected_indexes(gtmp,fun) # indexes of the atoms
  fo = open("PATH.OUT","w") # output file
  fo.write("# index of the atom, step in the path, x, y\n")
  ur = dr/np.sqrt(dr.dot(dr)) # unitary vector
  steps = [(gtmp.r[i] - r0).dot(ur) for i in inds] # proyect along that line
  inds = [i for (s,i) in sorted(zip(steps,inds))] # sort by step
  steps = sorted(steps) # sort the steps
  g = h.geometry
  for (i,s) in zip(inds,steps):
    fo.write(str(i)+"    "+str(s)+"   "+str(g.x[i])+"    "+str(g.y[i])+"\n")
  fo.close() # close file


def show_path_dos(qtwrap):
  """Show the the DOS in the path"""
  get = qtwrap.get
  calculate_path_dos(qtwrap) # calculate the path
  h = load_hamiltonian() # get the hmiltonian
  pols = int(get("pols_path")) # number of polynomials
  scale = kpm_scale(h)
  h.intra = h.intra/scale # normalize
  atoms = np.genfromtxt("PATH.OUT").transpose()[0] # indexes
  atoms = [int(a) for a in atoms] # indexes of the atoms
  remove_files("LDOS_*") # clean all the data
  ecut = min(np.abs(get("ecut_path"))/scale,0.98) # maximum energy, inside [-1,1]
  for iatom in atoms: # loop over atoms
    print("Calculating DOS in ",iatom)
    if h.has_spin: iatom = iatom*2 # if spinful
    mus = kpm.get_moments_ij(h.intra,n=pols,i=iatom,j=iatom) # calculate moments
    x = np.linspace(-ecut,ecut,int(get("num_ene_path"))) # energies
    y = kpm.generate_profile(mus,x) # calculate DOS
    xout,yout = x*scale,y/scale #renormalize
    yout = dos.convolve(xout,yout,delta=get("smearing_path_dos")) # add broadening
    dos.write_dos(xout,yout) # write dos in file
    fname = "LDOS_"+str(iatom)+".OUT" # name of the file
    shutil.copyfile("DOS.OUT",fname) # save the file
  execute_script("ql-dos-path  ")


def show_path(qtwrap):
  """Show the path followed in the DOS, when calculating several
  atoms"""
  calculate_path_dos(qtwrap) # calculate the path
  execute_script("ql-path  ")


def show_eigenvalues(qtwrap):
  """Show the eigenvalues"""
  get = qtwrap.get
  h = load_hamiltonian() # get the Hamiltonian
  if h.intra.shape[0]<2000:
    h.get_bands() # get the bandstructure
  else:
    ne = int(get("num_eigenvalues")) # number of eigenvalues
    h.get_bands(num_bands=ne) # get the bandstructure
  execute_script("ql-bands --dim 0")


def clear_removal():
  remove_files("SELECTED.INFO") # remove the file


def select_atoms():
  execute_script("ql-fast-pick write remove  ") # remove the file


def select_atoms_dos():
  execute_script("ql-fast-pick write  ") # remove the file


def select_path_atoms():
  """Draw a straight line with the mouse to set the initial/final atom
  for the "DOS in a line" tab - calculate_path_dos() above picks up its
  result (LINE_ATOMS.INFO) on the next click of Show path/Compute DOS in
  a line of atoms, same async pattern as select_atoms_dos() above."""
  execute_script("ql-pick-line ")
