from .qlinterface import execute_script, create_folder, save_state, load_state
from . import qtwrap
from . import hamiltoniantype
from . import latticeterms
import contextlib
import json
import os
import numpy as np
from .qh_interface import *
from pyqula import parallel
from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from qfluentwidgets import BodyLabel

def get_operator(h,opname,projector=False):
    """Return an operator"""
    if opname=="None": op = None # no operators
    elif opname=="Sx": op = h.get_operator("sx") # off plane case
    elif opname=="Berry": op = h.get_operator("berry") # off plane case
    elif opname=="Sy": op = h.get_operator("sy")# off plane case
    elif opname=="Sz": op = h.get_operator("sz")# off plane case
    elif opname=="Valley": op = h.get_operator("valley",projector=projector)
    elif opname=="IPR": op = h.get_operator("ipr")
    elif opname=="y-position": op = h.get_operator("yposition")
    elif opname=="x-position": op = h.get_operator("xposition")
    elif opname=="z-position": op = h.get_operator("zposition")
    elif opname=="Interface": op = h.get_operator("interface")
    elif opname=="Surface": op = h.get_operator("surface")
    elif opname=="Layer": op = h.get_operator("zposition")
    else: op = h.get_operator(opname)
    return op



# The operator names the "color by"/projection dropdowns offer, as
# get_operator() above accepts them. It used to be read from pyqula's
# operators.operator_list, which upstream removed as unused by pyqula
# itself; the choice of what a dropdown offers belongs to the interface.
# latticeterms.ITEM_RULES then filters it per lattice, Hilbert space and
# dimensionality.
OPERATOR_LIST = ["None","Sx","Sy","Sz","valley","sublattice","Berry",
    "valleyberry","IPR","electron","hole","Bulk","Surface",
    "xposition","yposition","zposition"]


def orbital_index(h,site,down=False):
    """The orbital of the electron of the given spin on `site`. pyqula
    orders the basis site by site, with 2 orbitals per site when spinful
    and 4 in Nambu (electron up, electron down, then the holes), so it is
    site, 2*site+s or 4*site+s. 0d's time evolution multiplied the spinful
    index by 4 for Nambu, which started the wavepacket on another site."""
    s = 1 if (down and h.has_spin) else 0
    if h.has_eh: return 4*site + s
    if h.has_spin: return 2*site + s
    return site


# The parameters the 2d and multilayer graphene sweeps can change, one per
# term field their sweep_parameter() writes. Set at runtime rather than in
# Designer, whose lists had Jx twice and no Jz or Rashba;
# latticeterms.ITEM_RULES drops the item of a hidden term.
SWEEP_PARAMETERS = ["Sublattice imbalance","Jx","Jy","Jz","Rashba","Haldane",
    "Kane-Mele","Antiferromagnetism","Fermi","s-wave pairing","Anti-Haldane"]


SPIN_OPERATORS = ("Sx","Sy","Sz")


def hamiltonian_for_operator(h,opname):
    """h, or a spinful copy of it when `opname` is a spin operator and h
    is spinless - which a mode that reduce()s the Hamiltonian it builds
    (hofstader1d) leaves it whenever no spin term is set. pyqula refuses a
    spin operator on a spinless Hamiltonian, and the spinful copy is the
    same, spin-degenerate, physics. A copy, since h may be the cached SCF
    result pickup_hamiltonian() handed out."""
    if opname in SPIN_OPERATORS and not h.has_spin:
        h = h.copy()
        h.turn_spinful()
    return h


def get_bands(h,window):
    """Compute the bandstructure of the system"""
    opname = window.getbox("bands_color")
    op = get_operator(h,opname) # get operator
    kpath = h.geometry.get_default_kpath(nk=int(window.get("nk_bands")))
    num_bands = int(window.get("nbands"))
    if num_bands<1: num_bands = None # all the eigenvalues
    if op is None: h = h.reduce() # reduce dimensionality if possible
    h.get_bands(operator=op,kpath=kpath,num_bands=num_bands)
    command = "ql-bands --dim "+str(h.dimensionality) 
    if op is not None: command += " --cblabel "+opname
    execute_script(command) # execute the command




def get_kdos(h,window):
    """Show the KDOS"""
    ew = window.get("kdos_ewindow")
    new = int(window.get("kdos_mesh")) # scale as kpoints
    energies = np.linspace(-ew,ew,new) # number of ene
    kpath = [[i,0.,0.] for i in np.linspace(0.,1.,new)]
    h = h.reduce() # reduce dimensionality if possible
    h.get_surface_kdos(energies=energies,delta=4*ew/new,kpath=kpath)
    command = "ql-kdos-both --input KDOS.OUT"
    execute_script(command) # execute the script




def get_surface_dos(h,window):
    """Show the KDOS"""
    ew = window.get("sdos_ewindow")
    delta = window.get("sdos_delta") or 1e-3 # avoid a division by zero below
    new = int(4*ew/delta) # scale as kpoints
    energies = np.linspace(-ew,ew,new) # number of ene
    h = h.reduce() # reduce dimensionality if possible
    h.get_surface_kdos(energies=energies,delta=delta)
    command = "ql-sdos --input KDOS.OUT"
    execute_script(command) # execute the script




def require_spinful(h,what):
    """Stop with an explanation a user can act on when `what` needs spin and
    h has none (a Spinless Hamiltonian type) - pyqula's own message asks for
    h.turn_spinful(). latticeterms also disables these buttons for Spinless
    (hamiltoniantype.SPIN_BUTTONS); this covers a Hamiltonian that arrives
    spinless another way."""
    if not h.has_spin:
        raise ValueError(what+" needs the electron spin, and this Hamiltonian "
            "is spinless. Choose Spinful or Nambu as the Hamiltonian type.")


def write_moments(h,nrep=5,nk=None):
    """Write MAGNETISM.OUT (x, y, z, mx, my, mz per site, nrep replicas) with
    the magnetic moment <sigma> of each site, the expectation value of the
    Pauli matrices over the occupied states (pyqula's get_magnetization(),
    mode "vev"): a fully polarized electron gives 1. h.write_magnetization()
    wrote the magnetic term of the Hamiltonian instead, the coefficient of
    sigma on each site: in energy units, and after a mean-field loop
    -(U/2)<sigma>, opposite to the moment. The k-mesh is the one an SCF
    Hamiltonian remembers, else nk (the page's SCF k-mesh field): pyqula's
    own default of 30 per direction took 27000 k-points in 3d, and a metal
    needs a finer mesh than an insulator either way."""
    kwargs = {}
    if getattr(h,"nk",None) is None and nk: kwargs["nk"] = int(nk)
    m = np.array(h.get_magnetization(**kwargs)) # (nsites,3)
    g = h.geometry
    for i,name in enumerate(["MX.OUT","MY.OUT","MZ.OUT"]):
        g.write_profile(m[:,i],name=name,normal_order=True,nrep=nrep)
    x,y,z,mx = np.genfromtxt("MX.OUT",ndmin=2).T[0:4]
    my = np.genfromtxt("MY.OUT",ndmin=2).T[3]
    mz = np.genfromtxt("MZ.OUT",ndmin=2).T[3]
    np.savetxt("MAGNETISM.OUT",np.array([x,y,z,mx,my,mz]).T)


def show_exchange(h,window,field=False):
    """Show the magnetic moment of every site, or with field=True the
    exchange field written in the Hamiltonian (Spin spirals' spin texture,
    which shows the spiral the user imposed)"""
    require_spinful(h,"The magnetization")
    # modes with no magnetization_nrep field of their own
    # (2dslab/hybridfilm/hybridribbon/multilayergraphene) use 5 replicas,
    # the default h.write_magnetization() had
    nrep = max([int(window.get("magnetization_nrep",default=5)),1]) # replicas
    if field: h.write_magnetization(nrep=nrep) # the field in H
    else: # the magnetic moments, on the SCF tab's k-mesh unless h has its own
        write_moments(h,nrep=nrep,nk=window.get("nk_scf",default=0))
    if window.getbox("magnetization_plot_mode")=="2D":
        execute_script("ql-magnetism2d")
    else: # 3D mode
        execute_script("ql-moments")


# The most k-points a per-direction count may expand to (nk**d in d
# dimensions) - 1000 per direction in 2d, 100 in 3d.
MAX_KMESH_POINTS = 10**6


def check_kmesh(nk,dimensionality,what):
    """Refuse a per-direction k-point count whose full mesh is too large to
    compute. pyqula's k-meshes (klist.kmesh) have nk**d points, so a 3d
    DOS at 1000 per direction is 10**9 k-points, which exhausts memory and
    takes the whole app down, every page with it - a clear error on this
    page instead. `what` names the calculation for the message."""
    if dimensionality<1: return
    total = nk**dimensionality
    if total<=MAX_KMESH_POINTS: return
    suggest = int(round(MAX_KMESH_POINTS**(1./dimensionality)))
    raise ValueError("The number of k-points for the %s is per direction, so "
        "%d gives a mesh of %d^%d = %.0e k-points in this %dD system, too many "
        "to compute. Use %d or less."
        % (what,nk,nk,dimensionality,float(total),dimensionality,suggest))


def get_dos(h,window,silent=False):
    nk = max([int(window.get("dos_nk")),1])
    delta = window.get("dos_delta") or 1e-3 # avoid a division by zero below
    ewindow = abs(window.get("dos_ewindow"))
    energies = np.linspace(-ewindow,ewindow,int(ewindow/delta*5)) # get the energies
    opname = window.getbox("dos_operator") # operator to project the DOS onto
    op = get_operator(h,opname) if opname else None
    # only without an operator: reduce() drops the spin of a Hamiltonian
    # with no spin term set, and pyqula refuses a spin operator on that
    if op is None: h = h.reduce()
    mode = window.getbox("dos_mode")
    # the Green-function DOS integrates adaptively and ignores nk; the
    # other two sum over a kmesh of nk**d points
    if mode!="Green": check_kmesh(nk,h.dimensionality,"density of states")
    if mode=="Green":
      h.get_dos(delta=delta,nk=nk,energies=energies,mode="Green",operator=op) # compute DOS
    elif mode=="KPM":
      h.get_dos(delta=delta,nk=nk,energies=energies,mode="KPM",operator=op) # compute DOS
    else:
      h.get_dos(delta=delta,nk=nk,energies=energies,operator=op) # compute DOS
    if not silent: execute_script("ql-dos --input DOS.OUT")



def save_for_script(h,path):
    """Pickle h for a ql-* script to load and compute with. pyqula's
    heavy-fermion builder attaches add_kondo to the Hamiltonian instance as
    a bound method, and a pickle holding a bound method of the object being
    pickled can't be loaded back ("'Hamiltonian' object has no attribute
    'add_kondo'") - so such attributes are dropped from a copy first; the
    script never calls them."""
    import types
    if any(isinstance(v,types.MethodType) for v in vars(h).values()):
        h = h.copy()
        for name,value in list(vars(h).items()):
            if isinstance(value,types.MethodType): delattr(h,name)
    h.save(path)


def get_site_dos(h,window,use_kpm=False):
    """Open the interactive Site DOS view: a geometry subplot on the
    left (click a site, or drag a lasso to select several at once - the
    same LassoSelector engine as the "Select atoms to remove" picker)
    and a DOS subplot on the right, recomputed on every selection change
    - see utilities/ql-site-dos. The DOS itself has to be (re)computed
    inside that subprocess, in response to its own matplotlib
    pick_event/lasso callback, so what's handed off here is the built
    Hamiltonian (pickled) rather than a single precomputed DOS.OUT.
    use_kpm picks the diagonalization method: KPM for the modes whose
    Hamiltonians are too large for exact diagonalization (huge_0d, tbg,
    hofstader1d - wired with use_kpm=True in their own <mode>.py), ED
    (the h.get_dos default) for every other mode."""
    # a dedicated filename, not the "hamiltonian.pkl" default: that one is
    # pickup_hamiltonian()'s canonical SCF result (written by
    # solve_scf()'s own hscf.save() above), and this handler runs regardless of
    # whether "do_scf" is checked - saving over the default here would
    # silently clobber the converged SCF Hamiltonian with a fresh one
    hfile = "SITE_DOS_HAMILTONIAN.pkl"
    save_for_script(h,hfile) # loaded back by ql-site-dos
    ewindow = abs(window.get("site_dos_ewindow"))
    delta = window.get("site_dos_delta") or 1e-3 # avoid a division by zero below
    nk = max([int(window.get("site_dos_nk")),1])
    check_kmesh(nk,h.dimensionality,"site-resolved density of states")
    command = "ql-site-dos --hamiltonian "+hfile+" --ewindow "+str(ewindow)+" --delta "+str(delta)+" --nk "+str(nk)
    if use_kpm: command += " --kpm True"
    execute_script(command)


def get_berry1d(h,window):
    """Get the one dimensional Berry curvature"""
    ks = h.geometry.get_default_kpath(
            nk=int(window.get("topology_nk")))  # write klist
    opname = window.getbox("topology_operator")
    op = get_operator(h,opname,projector=True) # get operator
    topology.write_berry(h,ks,operator=op)
    command = "ql-berry1d  --label True " 
    if opname!="None": command += " --mode "+opname
    execute_script(command)





def get_berry2d(h,window):
    """Get the Berry curvature"""
    nk = int(np.sqrt(window.get("topology_nk")))
    opname = window.getbox("topology_operator")
    op = get_operator(h,opname,projector=True) # get operator
    h.get_berry_curvature(nk=nk,operator=op)
    execute_script("ql-map2d --input BERRY_MAP.OUT --xlabel px --ylabel py --zlabel '$\\Omega$' --show_cuts False --title 'Berry curvature map'")


def get_kdos_bands(h,window):
    """Get the kdos of the bands"""
    get = window.get
    energies = np.linspace(-get("window_kbands"),get("window_kbands"),int(get("ne_kbands")))
    nk = int(get("nk_kbands",default=100))
    if nk==0: nk = 100 # workaround
    op = window.getbox("operator_kdos") # get the operator
    h.get_kdos_bands(scale=get("scale_kbands"),
                 operator=op,
                energies=energies,delta=get("delta_kbands"),
                   ntries=int(get("nv_kbands")),nk=nk)
    if h.dimensionality==2:
        execute_script("ql-dosbands --input KDOS_BANDS.OUT ")
    if h.dimensionality==1:
        execute_script("ql-dosbands1d --input KDOS_BANDS.OUT ")



IETS_WARN_MINUTES = 10


def iets_qdos_seconds(h,ne,nq,nk):
    """Rough time of get_iets_qdos() on 4 threads: linear in the energies,
    the q-points and the k-points, and the fourth power of the matrix
    dimension on top of a fixed cost per point. Measured on honeycomb zigzag
    ribbons: 0.09 s per energy and k-point at dimension 80, 0.017 s at 48;
    and 1.4e-6 s on the two-site sheet."""
    nks = np.asarray(nk).ravel()
    nkpoints = np.prod(nks) if len(nks)>1 else float(nks[0])**h.dimensionality
    return ne*nq*nkpoints*(0.0925*(h.intra.shape[0]/80.)**4 + 1.4e-6)


def get_iets_qdos(h,window):
    """Get the momentum-resolved inelastic (spin-flip) response, i.e. the
    RPA spin-excitation dispersion along a q-path - the magnetic analog of
    get_kdos_bands. Needs a mean-field Hamiltonian with an onsite H.V
    (converged via "Solve SCF" with do_scf checked) - pyqula raises if H.V
    is missing or has non-onsite (V1/V2/J-neighbor) support."""
    require_spinful(h,"Inelastic (spin-flip) tunneling")
    get = window.get
    energies = np.linspace(0.,get("window_iets"),int(get("ne_iets")))
    nq = int(get("nq_iets"))
    # a mean-field state is self-consistent only on the k-mesh of its loop,
    # which h.nk remembers, and pyqula refuses any other one: nk=None takes
    # it. The field of the page is for a Hamiltonian from no loop
    nk = None if getattr(h,"nk",None) is not None else int(get("nk_iets"))
    minutes = iets_qdos_seconds(h,len(energies),nq,nk or h.nk)/60.
    if minutes>IETS_WARN_MINUTES:
        took = ("%.0f minutes" % minutes if minutes<120
                else "%.0f hours" % (minutes/60.))
        warn(window,"Long calculation","The spin excitations will take "
            "roughly %s with these settings, and cannot be cancelled. A "
            "smaller structure is by far the largest saving, then fewer "
            "q-points, energies or k-points." % took)
    qout,es,chimap = h.get_qdos_iets(energies=energies,nq=nq,
                nk=nk,delta=get("delta_iets"))
    fo = open("IETS_QDOS.OUT","w") # open file
    for iq in range(len(chimap)): # loop over q-points
      for (ie,ce) in zip(es,chimap[iq]): # loop over energies
        fo.write(str(iq/len(chimap))+"   ")
        fo.write(str(ie)+"   ")
        fo.write(str(ce)+"\n")
      fo.flush()
    fo.close()
    if h.dimensionality==1:
        execute_script("ql-dosbands1d --input IETS_QDOS.OUT --title 'IETS (momentum-resolved)'")
    else:
        execute_script("ql-dosbands --input IETS_QDOS.OUT --zlabel 'Im $\\chi$' --title 'IETS (momentum-resolved)'")




# the energies of the real-space IETS map, and the largest island it is
# computed for: about 3 s per energy at 60 sites, so about 2 minutes
IETS_LDOS_ENERGIES = 40
IETS_LDOS_MAX_SITES = 60


def get_iets_ldos(h,window):
    """Get the real-space inelastic (spin-flip) response over a range of
    energies, all computed in a single call (h.get_iets_ldos accepts an
    energy array) - the 0d (finite system) analog of get_iets_qdos, since
    a 0d system has no Brillouin zone to scan a q-path over. Mirrors
    get_multildos: reuses ql-multildos's spatial-map-next-to-total-curve
    viewer (with an energy slider) instead of a single-energy snapshot, by
    writing the same MULTILDOS/ folder layout multi_ldos_tb writes (see
    pyqula/ldos.py) by hand - there is no pyqula "multi-energy IETS"
    helper to call, and pysrc/pyqula/ is vendored/black-box so one isn't
    added there. Needs a mean-field Hamiltonian with an onsite H.V, same
    requirement as get_iets_qdos above."""
    require_spinful(h,"Inelastic (spin-flip) tunneling")
    get = window.get
    ewin = get("window_iets")
    delta = get("delta_iets")
    ne = IETS_LDOS_ENERGIES
    n = len(h.geometry.r)
    if n>IETS_LDOS_MAX_SITES:
        # pyqula builds the full 3N x 3N spin response of the island, at a
        # cost that grows as the fifth power of the number of sites: on a
        # 4-thread workstation 0.5 s per energy at 42 sites, 32 s at 96, so
        # the default 193-site island would take about a day
        minutes = 0.5*(n/42.)**5*ne/60.
        took = ("%.0f minutes" % minutes if minutes<120
                else "%.0f hours" % (minutes/60.))
        raise ValueError("The real-space IETS builds the full spin response "
            "of the island, and its cost grows as the fifth power of the "
            "number of sites. This island has %d sites, which would take "
            "roughly %s. Use an island of at most %d sites, by lowering "
            "its Width in the Geometry tab." % (n,took,IETS_LDOS_MAX_SITES))
    energies = np.linspace(-ewin,ewin,ne)
    r,ds = h.get_iets_ldos(e=energies,delta=delta) # (ne,nsites), all energies at once
    fs.rmdir("MULTILDOS") # remove any previous folder
    fs.mkdir("MULTILDOS") # create folder
    fo = open("MULTILDOS/MULTILDOS.TXT","w") # names of the per-energy files
    for (e,d) in zip(energies,ds): # loop over energies
        name0 = "LDOS_"+str(e)+"_.OUT"
        ldos.write_ldos(r[:,0],r[:,1],d,output_file="MULTILDOS/"+name0)
        fo.write(name0+"\n")
    fo.close()
    total = np.array([np.sum(d) for d in ds]) # total (site-summed) IETS vs energy
    dos.write_dos(energies,total,output_file="MULTILDOS/DOS.OUT")
    execute_script("ql-multildos --title 'Real-space IETS' --zlabel 'Im $\\chi$' "
                   "--dlabel 'Total IETS' --dtitle 'Total IETS vs energy'")




# item of the sweep_parameter dropdown (SWEEP_PARAMETERS) -> the term field
# it writes; an integer selects one component of the exchange vector
_SWEEP_FIELDS = {"Sublattice imbalance":"mAB","Antiferromagnetism":"mAF",
    "Kane-Mele":"kanemele","Rashba":"rashba","Haldane":"haldane",
    "Anti-Haldane":"antihaldane","s-wave pairing":"swave","Fermi":"fermi",
    "Jx":0,"Jy":1,"Jz":2}

# item of the sweep_task dropdown -> the script that plots SWEEP.OUT
_SWEEP_SCRIPTS = {"DOS":"ql-sweep-dos","Indirect gap":"ql-indirect-gap",
    "Chern number":"ql-chern-evolution","Eigenvalues":"ql-sweep-eigenvalues"}


def set_sweep_value(qtwrap,pname,p):
    """Write the value `p` of the swept parameter into its term field.
    Jx/Jy/Jz share one vector field, "Jx, Jy, Jz": one of its components
    changes and the other two stay."""
    field = _SWEEP_FIELDS[pname]
    if isinstance(field,int):
        J = [float(x) for x in np.real(qtwrap.get_array("exchange"))]
        J = (J+[0.,0.,0.])[0:3] # a field with fewer numbers is padded
        J[field] = float(p)
        qtwrap.modify("exchange",", ".join(str(x) for x in J))
    else: qtwrap.modify(field,p)


def sweep_parameter(qtwrap,pickup_hamiltonian):
    """Repeat one calculation while a parameter goes over a range - the
    Sweep tab of 2d and multilayergraphene. Each value is written into the
    field of the parameter, so with the mean field on pickup_hamiltonian()
    solves it again at every point."""
    get = qtwrap.get
    pname = qtwrap.getbox("sweep_parameter")
    task = qtwrap.getbox("sweep_task") # type of computation
    ps = np.linspace(get("sweep_initial"),get("sweep_final"),
               int(get("sweep_steps")))
    out = [] # rows of SWEEP.OUT
    for p in ps: # loop over the values
        set_sweep_value(qtwrap,pname,p)
        h = pickup_hamiltonian()
        if task=="DOS":
            get_dos(h,qtwrap,silent=True)
            es,ds = np.genfromtxt("DOS.OUT",ndmin=2).T[0:2]
            out += [[p,e,d] for (e,d) in zip(es,ds)]
        elif task=="Indirect gap": out.append([p,h.get_gap()])
        elif task=="Chern number":
            out.append([p,h.get_chern(nk=int(np.sqrt(get("topology_nk"))))])
        elif task=="Eigenvalues":
            out += [[p,e] for e in h.get_bands()[1]]
        else: raise ValueError("Unknown sweep task: %r" % task)
    np.savetxt("SWEEP.OUT",np.array(out))
    execute_script(_SWEEP_SCRIPTS[task]+" SWEEP.OUT")


def get_chern(h,window):
    """Get the Chern number"""
    nk = int(np.sqrt(window.get("topology_nk")))
    opname = window.getbox("topology_operator")
    op = get_operator(h,opname,projector=True) # get operator
    h.get_chern(nk=nk,operator=op)
    execute_script("ql-chern BERRY_CURVATURE.OUT %s" % (opname or "None"))

def get_fermi_surface(h,window):
    e = window.get("fs_ewindow")
    energies = np.linspace(-e,e,100)
    nk = int(window.get("fs_nk")) # number of kpoints
    # only tbg has the number-of-states field, and a missing one reads 0:
    # None means all of them, since pyqula refuses to compute no states
    numw = int(window.get("fs_numw")) or None
    delta = window.get("fs_delta")
    operator = window.getbox("fs_operator")
    # only without an operator - see get_dos()
    if operator in (None,"","None"): h = h.reduce()
    h.get_multi_fermi_surface(nk=nk,energies=energies,
        delta=delta,nsuper=1,numw=numw,operator=operator)
    execute_script("ql-multifermisurface")



def get_qpi(h,window):
    e = window.get("qpi_ewindow")
    energies = np.linspace(-e,e,100)
    nk = int(window.get("qpi_nk")) # number of kpoints
    delta = window.get("qpi_delta")
    h = h.reduce() # reduce dimensionality if possible
    h.get_qpi(nk=nk,energies=energies,delta=delta) # compute the QPI
    execute_script("ql-multiqpi")









# VJinteraction's use_jax=True path names its solvers "linear_mixing"/
# "error_gradient" (its public, physically-descriptive names - see
# pysrc/pyqula/selfconsistency/spinspin.py's docstring) and passes
# "newton_krylov" straight through unchanged (not one of its renamed pair);
# Vinteraction's own use_jax=True path (densitydensity_jax.py) still uses
# the older internal names "fixed_point"/"lbfgs" for the same two renamed
# algorithms, but likewise accepts "newton_krylov" verbatim - translated
# here rather than in pyqula, since VJinteraction and Vinteraction are two
# different upstream entry points that happen to expose the same solvers
# under different names. The dropdown's own "krylov" is friendlier than
# either upstream spelling, so both paths need it translated to
# "newton_krylov".
_VJINTERACTION_SOLVER_NAMES = {"krylov": "newton_krylov"}
_VINTERACTION_SOLVER_NAMES = {"error_gradient": "lbfgs", "linear_mixing": "fixed_point",
                               "krylov": "newton_krylov"}

def get_scf_solver_kwargs(h,window,for_vjinteraction):
    """use_jax=True/solver=.../maxiter=... kwargs for the SCF solver
    dropdown + max-iterations field, or {} when the solver choice doesn't
    apply. use_jax=True only supports a normal-state (has_eh=False)
    Hamiltonian, and jax is a required dependency (requirements.txt) - but
    a stale install (installed before jax was promoted from a best-effort
    extra to a hard requirement, or a manual pip failure) can still be
    missing it, so this still checks rather than assuming. A BdG
    Hamiltonian (swave/pwave pairing added in generate_hamiltonian) or a
    missing jax both silently fall back to the existing plain-mixing
    behavior instead of raising, since the dropdown offers no "default"
    option to fall back to explicitly. maxiter is always returned
    (independent of jax/pairing) since it's honored by both the jax and
    plain-mixing SCF loops."""
    maxiter = int(window.get("scf_maxite",default=100))
    if h.has_eh: return dict(maxiter=maxiter)
    import importlib.util
    if importlib.util.find_spec("jax") is None: return dict(maxiter=maxiter) # stale install missing it
    solver = window.getbox("scf_solver")
    if for_vjinteraction: solver = _VJINTERACTION_SOLVER_NAMES.get(solver,solver)
    else: solver = _VINTERACTION_SOLVER_NAMES[solver]
    return dict(use_jax=True,solver=solver,maxiter=maxiter)


def _scf_has_pairing(qtwrap):
    """Whether the Hamiltonian this page currently describes will end up
    with has_eh=True - mirrors the h.has_eh check get_scf_solver_kwargs()
    makes on a real Hamiltonian, but computed without one (raw form state
    only), for pyqula_code_scf_block() below (which runs before any
    Hamiltonian is actually built). True whenever "Nambu" is selected
    (generate_hamiltonian()/every mode's initialize() unconditionally call
    h.setup_nambu_spinor() under Nambu, setting has_eh=True even with
    swave/pwave both left at zero - see hamiltoniantype.py), or a
    lattice-restricted/non-hamiltoniantype-aware mode still has a nonzero
    swave/pwave field (the pre-hamiltoniantype fallback, kept for modes
    without a hamiltonian_type combobox)."""
    if hamiltoniantype.wants_nambu(qtwrap): return True
    form = qtwrap.form
    for name in ("swave","pwave"):
        field = getattr(form,name,None)
        if field is not None and termhighlight.is_nonzero_value(field.text()):
            return True
    return False


def pyqula_code_scf_block(qtwrap,richer=False):
    """Return the lines of pyqula code that reproduce the mean-field solve
    a "Solve SCF" click would run right now, for codeview.py's "pyqula
    code" tab (called from a mode's own get_pyqula_code() when the SCF
    switch is on) - a literal mirror of solve_scf() above (richer=False,
    used by 0d.py/1d.py, which call this file's own solve_scf()) or of
    2d.py's own richer solve_scf() (richer=True: passes tol=<scf_error>
    instead of T=<smearing_scf>, and has no extra_electron term in its
    filling). Branches on hamiltoniantype.wants_spin(qtwrap) the same way
    solve_scf() branches on h.has_spin: meanfield.VJinteraction with
    J1/J2/J3 for a spinful Hamiltonian (for_vjinteraction=True for the
    solver-name translation below), meanfield.Vinteraction without them
    for a spinless one. Like the button it passes check_convergence=False
    and keeps scf.hamiltonian, since h.get_mean_field_hamiltonian() raises
    when the loop stops at maxiter, where the window keeps the last
    iteration and warns."""
    get = qtwrap.get
    getbox = qtwrap.getbox
    has_spin = hamiltoniantype.wants_spin(qtwrap)
    lines = []
    lines.append("")
    lines.append("# --- self-consistent mean field (SCF) ---")
    lines.append("from pyqula import meanfield, scftypes")
    lines.append("mf = scftypes.guess(h, mode=%r)" % getbox("scf_initialization"))
    lines.append("filling = %r %% 1." % get("filling_scf"))
    if not richer:
        lines.append("filling += %r / h.intra.shape[0]" % get("extra_electron"))
    kwargs = [
      "nk=%d" % int(get("nk_scf")), "filling=filling",
      "U=%r" % (get("U") if has_spin else 0.0), "V1=%r" % get("V1"), "V2=%r" % get("V2"),
    ]
    if has_spin:
        kwargs += ["J1=%r" % get("J1"), "J2=%r" % get("J2"), "J3=%r" % get("J3")]
    kwargs.append("mf=mf")
    kwargs.append("mix=%r" % get("mix_scf"))
    if richer: kwargs.append("tol=%r" % get("scf_error",default=1e-5))
    else: kwargs.append("T=%r" % get("smearing_scf"))
    kwargs.append("verbose=1")
    kwargs.append("maxiter=%d" % int(get("scf_maxite",default=100)))
    import importlib.util
    if importlib.util.find_spec("jax") is not None and not _scf_has_pairing(qtwrap):
        kwargs.append("use_jax=True")
        names = _VJINTERACTION_SOLVER_NAMES if has_spin else _VINTERACTION_SOLVER_NAMES
        solver = names.get(getbox("scf_solver"),getbox("scf_solver"))
        kwargs.append("solver=%r" % solver)
    call = "meanfield.VJinteraction" if has_spin else "meanfield.Vinteraction"
    lines.append("# keep the last iteration if the loop stops at maxiter, as the window does")
    lines.append("scf = %s(h, check_convergence=False," % call)
    lines.append("    " + ", ".join(kwargs) + ")")
    lines.append("h = scf.hamiltonian")
    lines.append("h.save()")
    return lines


def warn(window,title,content):
  """Show a warning on the page a handler belongs to, for a calculation that
  finished but whose result needs a caveat. Inside run_calculation.py's
  child process `window` is a DictForm with no page, so the warning goes to
  qtwrap.WARNINGS_FILE in the scratch dir, which the parent shows once the
  child exits (qtwrap.run_calculation_subprocess())."""
  page = window._current_page()
  if isinstance(page,QtWidgets.QWidget):
      qtwrap.notify_warning(page,title,content)
  else:
      with open(qtwrap.WARNINGS_FILE,"a") as f: f.write(title+"\t"+content+"\n")


# the causes pyqula records in scf.held_by that hold the loop whatever its
# iterations, mixing or guess (pyqula scftk/convergence.py); for "charge"
# and "kpm_single" pyqula itself advises more iterations or a smaller mix
SCF_HELD_BY_SETUP = ("zero_temperature", "kpm_nambu", "paired", "stop_file")


def warn_if_scf_unconverged(scf,window):
  """Keep an SCF that stopped at its Max iterations cap, as the user guide
  promises, but say so in the window. Before, the solve behind most modes
  died on it ("'NoneType' object has no attribute 'save'", since
  h.get_mean_field_hamiltonian() returns None then), and 2d/3d's saved the
  unconverged result with a warning only printed to stdout."""
  if scf.converged: return
  if getattr(scf,"held_by",None) in SCF_HELD_BY_SETUP:
    # pyqula names a cause that more iterations cannot fix (a paired
    # state's chemical potential, T=0 steps, a STOP file, ...), so the
    # max-iterations advice would not help: say what pyqula says, in its
    # own keyword names
    from pyqula.scftk import convergence
    try: convergence.require_converged(scf)
    except convergence.MeanFieldConvergenceError as e: why = str(e)
    else: why = "pyqula gave no reason"
    warn(window,"SCF not converged",
        "The results use the last iteration of the self-consistent loop, "
        "which did not converge. pyqula says: %s." % why)
    return
  warn(window,"SCF not converged",
      "The self-consistent loop stopped after %d iterations without "
      "converging, so the results use its last iteration. Raise Max "
      "iterations, lower Mixing, or try a different Initialization."
      % int(window.get("scf_maxite",default=100)))


def solve_scf(h,window):
  """Perform a selfconsistent calculation"""
  get = window.get # redefine
  scfin = window.getbox("scf_initialization")
  mf = scftypes.guess(h,mode=scfin)
  nk = int(get("nk_scf"))
  # U is hidden for a spinless Hamiltonian (hamiltoniantype.SPIN_TERMS),
  # and pyqula refuses a nonzero one there, so a stale value is dropped
  U = get("U") if h.has_spin else 0.0
  V1 = get("V1")
  V2 = get("V2")
  filling = get("filling_scf")
  filling = filling%1. # filling
  extrae = get("extra_electron")
  filling += extrae/h.intra.shape[0] # extra electron
  mix = get("mix_scf")
  T = get("smearing_scf") # thermal smearing of the SCF loop's occupations
  # the same dispatch h.get_mean_field_hamiltonian() makes (VJinteraction
  # for a spinful Hamiltonian, Vinteraction for a spinless one), called
  # directly because the bound method hands back None instead of the last
  # iterate when the loop hits its iteration cap
  if h.has_spin: # J1/J2/J3 exchange has no meaning without a spin degree
                 # of freedom - the spin-spin solver itself refuses a
                 # spinless h (returns NotImplemented), so route those to
                 # the plain density-density solver below instead
    J1 = get("J1")
    J2 = get("J2")
    J3 = get("J3")
    scf = meanfield.VJinteraction(h,check_convergence=False,
                  nk=nk,filling=filling,U=U,V1=V1,V2=V2,
                  J1=J1,J2=J2,J3=J3,
                  mf=mf,mix=mix,T=T,verbose=1,
                  **get_scf_solver_kwargs(h,window,for_vjinteraction=True)
                  )
  else:
    scf = meanfield.Vinteraction(h,check_convergence=False,
                  nk=nk,filling=filling,U=U,V1=V1,V2=V2,
                  mf=mf,T=T,
                  mix=mix,
                  verbose=1,
                  **get_scf_solver_kwargs(h,window,for_vjinteraction=False)
                  )
  warn_if_scf_unconverged(scf,window)
  hscf = scf.hamiltonian
  # write atomically (temp name + os.replace): pickup_hamiltonian() treats
  # os.path.exists("hamiltonian.pkl") as "a valid cached solve exists", so a
  # solve killed mid-write (e.g. a cancelled subprocess-based calculation -
  # see qtwrap.run_calculation_subprocess()) must never leave a half-written
  # file there for the next click to mistake for one. os.replace() is an
  # atomic overwrite on both POSIX and Windows, unlike os.rename().
  hscf.save(output_file="hamiltonian.pkl.tmp")
  os.replace("hamiltonian.pkl.tmp","hamiltonian.pkl")


def solve_scf_identify_symmetry_breaking(h,window):
  """Perform a selfconsistent calculation, converging on a tol
  threshold (the "SCF error" field) rather than solve_scf()'s thermal
  smearing, then identify and report the broken symmetry - used by 2d.py
  and 3d.py, which need this richer variant instead of plain solve_scf().
  Like solve_scf(), it calls meanfield.VJinteraction/Vinteraction directly,
  here also because it needs the SCF object itself for
  scf.identify_symmetry_breaking()."""
  scfin = window.getbox("scf_initialization")
  get = window.get # redefine
  mf = scftypes.guess(h,mode=scfin)
  nk = int(get("nk_scf"))
  # U is hidden for a spinless Hamiltonian (hamiltoniantype.SPIN_TERMS),
  # and pyqula refuses a nonzero one there, so a stale value is dropped
  U = get("U") if h.has_spin else 0.0
  V1 = get("V1")
  V2 = get("V2")
  filling = get("filling_scf")
  filling = filling%1.
  error = get("scf_error",default=1e-5) # error in the mean field
  mix = get("mix_scf")
  if h.has_spin: # J1/J2/J3 exchange has no meaning without a spin degree
                 # of freedom - see solve_scf(), which this mirrors
    J1 = get("J1")
    J2 = get("J2")
    J3 = get("J3")
    scf = meanfield.VJinteraction(h,check_convergence=False,
                  nk=nk,filling=filling,U=U,V1=V1,V2=V2,
                  J1=J1,J2=J2,J3=J3,
                  mf=mf,mix=mix,tol=error,verbose=1,
                  **get_scf_solver_kwargs(h,window,for_vjinteraction=True)
                  )
  else:
    scf = meanfield.Vinteraction(h,check_convergence=False,
                  nk=nk,filling=filling,U=U,V1=V1,V2=V2,
                  mf=mf,
                  mix=mix,tol=error,verbose=1,
                  **get_scf_solver_kwargs(h,window,for_vjinteraction=False)
                  )
  warn_if_scf_unconverged(scf,window)
  mfname = scf.identify_symmetry_breaking(as_string=True)
  window.modify("identified_mean_field",mfname) # window is the qtwrap
                 # module here (not a page object), so this must go
                 # through modify() rather than a page's .set() method
  # write atomically - see solve_scf()'s comment for why
  scf.hamiltonian.save(output_file="hamiltonian.pkl.tmp")
  os.replace("hamiltonian.pkl.tmp","hamiltonian.pkl")


# the state of the page hamiltonian.pkl was solved for, in the scratch
# folder next to it (so Save/Load Results carries the two together)
SCF_FINGERPRINT_FILE = "hamiltonian_scf.json"


def run_scf(qtwrap,solve):
    """Run `solve`, a mode's zero-arg "Solve SCF" handler, and record which
    state of the page its solution belongs to. The fingerprint is taken
    before the solve: a field edited while it runs then differs from it, and
    the next calculation solves again instead of taking the solution of the
    old value for the new one."""
    fingerprint = qtwrap.scf_fingerprint()
    # a solve that dies half way must not leave the previous solution
    # looking like the one of these parameters
    if os.path.exists(SCF_FINGERPRINT_FILE): os.remove(SCF_FINGERPRINT_FILE)
    solve()
    with open(SCF_FINGERPRINT_FILE,"w") as f: json.dump(fingerprint,f)


def scf_is_current(qtwrap):
    """Whether hamiltonian.pkl is the mean-field solution of the parameters
    the page shows now"""
    if not os.path.exists("hamiltonian.pkl"): return False
    try:
        with open(SCF_FINGERPRINT_FILE) as f: solved = json.load(f)
    except (OSError,ValueError): return False
    return solved==qtwrap.scf_fingerprint()


def add_strain(h,window):
    """Add strain to a Hamiltonian"""
    get = window.get
    if get("strain_strength")!=0.0:
        stype = window.getbox("strain_type")
        if stype=="Radial scalar": # radial scalar
            f0 = potentials.radial_decay
            smode="scalar" # mode of the strain
        elif stype=="Radial vector": # radial scalar
            from pyqula.potentialtk.vectorprofile import radial_vector_decay
            f0 = radial_vector_decay
            smode="non_uniform" # mode of the strain
        else: raise ValueError("Unknown strain_type: %r" % stype)
        fs = f0(v0=1.+get("strain_strength"),
                   voo=1.0,rl=get("strain_decay"))
        h.add_strain(fs,mode=smode)




def get_z2(h,window):
    nk = int(np.sqrt(window.get("topology_nk")))
    try:
        topology.z2_vanderbilt(h,nk=nk,nt=nk//2) # calculate z2 invariant
    except (np.linalg.LinAlgError,ValueError) as e:
        # the Wilson loop of the occupied bands dies in an SVD or a matmul
        # when their number changes across the zone, i.e. on a metal (tmdc's
        # default NbSe2, a kagome lattice at half filling) - say that
        # instead of numpy's array-shape error
        # (LinAlgError is itself a ValueError; any other one is not this)
        # (newer pyqula checks this itself, up front, with "not separated by
        # a gap"; older ones died later in the SVD/matmul with "mismatch")
        if not isinstance(e,np.linalg.LinAlgError) and not any(
                m in str(e) for m in ("mismatch","not separated by a gap")): raise
        raise ValueError("The Z2 invariant needs a gap at the Fermi level: "
            "the number of occupied bands has to be the same at every k-point, "
            "and here it changes, so the system is a metal at this Fermi "
            "energy. Move the Fermi energy into a gap, or open one first."
            ) from e
    execute_script("ql-wannier-center  ") # plot the result



def get_multildos(h,window):
    ewin = window.get("multildos_ewindow")
    nrep = int(max([1,window.get("multildos_nrep")]))
    nk = int(max([1,window.get("multildos_nk")]))
    # only tbg has the number-of-states field; a page without it reads 0,
    # and num_bands=0 asks pyqula for no states at all: None means all of them
    numw = int(window.get("multildos_numw")) or None
    ne = 100 # 100 points
    delta = window.get("multildos_delta")
    proj = window.getbox("basis_ldos")
    if proj=="Real space atomic orbitals":  projection = "atomic"
    else: projection = "TB" # default one
    h = h.reduce() # reduce dimensionality if possible
    # energies=/num_bands= are pyqula's names: this used to pass es=/numw=,
    # which the old multi_ldos_tb swallowed in a **kwargs it never read, so
    # the energy window and number of states were silently the defaults
    kwargs = dict(energies=np.linspace(-ewin,ewin,ne),nk=nk,delta=delta,
                  nrep=nrep,num_bands=numw,projection=projection)
    if projection=="atomic": kwargs["ratomic"] = window.get("ratomic_ldos")
    h.get_multildos(**kwargs)
    if projection=="TB": execute_script("ql-multildos ")
    else: execute_script("ql-multildos --grid True")



def get_interactive_ldos(h,window):
    """Open the interactive multi-energy LDOS view (window_ldos/nsuper_ldos/
    nk_ldos/ne_ldos/delta_ldos fields) - shared by hofstader1d/hybridribbon/
    multilayergraphene, whose per-mode files used to carry this verbatim.
    Not the same field convention as get_multildos() above (multildos_*,
    used by 0d/huge_0d/tbg), so kept as a separate function rather than
    merged into it."""
    ewin = window.get("window_ldos")
    nrep = int(window.get("nsuper_ldos"))
    nk = int(window.get("nk_ldos"))
    ne = int(window.get("ne_ldos"))
    delta = window.get("delta_ldos")
    h.get_multildos(energies=np.linspace(-ewin,ewin,ne),nk=nk,delta=delta,nrep=nrep)
    execute_script("ql-multildos ")


def build_embedding_hamiltonian(g,window):
    """Build the spinful Hamiltonian from geometry g for the embedding
    modes - shared by impurity_embedding/ribbon_embedding, whose
    initialize() used to carry this verbatim (only get_geometry() and
    LATTICES differ between the two modes)"""
    get = window.get
    h = g.get_hamiltonian(has_spin=True)
    h.add_zeeman(window.get_array("exchange")) # Zeeman fields
    lattice = window.getbox("lattice")
    latticeterms.add_staggered_term(h,"mAB",get("mAB"),lattice)  # sublattice imbalance
    h.add_rashba(get("rashba"))  # Rashba field
    latticeterms.add_staggered_term(h,"mAF",get("mAF"),lattice)  # AF order
    h.shift_fermi(get("fermi")) # shift fermi energy
    for term in ("kanemele","haldane","antihaldane","antikanemele"): # honeycomb-only
        latticeterms.add_lattice_term(h,term,get(term),lattice)
    if get("swave")!=0.: h.add_swave(get("swave"))
    p = window.get_array("pwave")
    if np.sum(np.abs(p))>0.0:
        h.add_pairing(d=p,mode="triplet",delta=1.0)
    return h


def get_impurity_matrix(h0,window):
    """Get the impurity matrix: shared by impurity_embedding/ribbon_embedding,
    whose per-mode files used to carry this verbatim"""
    get = window.get
    n = int(get("nsuper_impurity")) # supercell for the impurities
    if n>1: h0 = h0.supercell(n) # create the supercell
    h = h0.copy()*0. # initialize
    v = get("impurity_potential") # (additional) potential in this site
    jv = window.get_array("impurity_exchange") # (additional) Zeeman field
    from pyqula import potentials
    pot_ons = 0. # initialize
    pot_j = 0. # initialize
    try: # many impurities
        inds = np.genfromtxt("IMPURITY_SITES.OUT") # read the indexes
        if inds.shape==(): inds = [inds] # just one number
        print(inds)
    except: inds = [0] # just the first site
    for i in inds:
        i = int(i) # to integer
        imp_ons = potentials.impurity(h.geometry.r[i],v=v) # onsite
        imp_j = potentials.impurity(h.geometry.r[i],v=jv) # exchange
        pot_ons = pot_ons + imp_ons # add contribution
        pot_j = pot_j + imp_j # add contribution
    h.add_onsite(pot_ons) # add the onsite
    h.add_exchange(pot_j) # add the exchange
    return h+h0 # return the defective Hamiltonian


@contextlib.contextmanager
def _explain_singular_embedding():
    """pyqula's Dyson solve fails with a bare "Singular matrix" when the
    complex energy sits too close to a pole; say which field to raise
    instead. pyqula picks the k-integration of the host itself (adaptive in
    2D, decimation in 1D), so the smearing is the only knob left."""
    try:
        yield
    except np.linalg.LinAlgError as e:
        raise ValueError("The embedding's Green's function is singular at "
            "this energy. Raise the smearing.") from e


def get_embedding_ldos(h,window):
    """Embed the impurity matrix and compute/plot the LDOS - shared by
    impurity_embedding/ribbon_embedding"""
    get = window.get
    vintra = get_impurity_matrix(h,window)
    ns0 = int(get("nsuper_impurity")) # supercell of the impurity
    eb = embedding.Embedding(h,m=vintra,nsuper=ns0)
    e = get("energy_embedding_ldos") # energy
    delta = get("delta_embedding_ldos") # energy
    ns = int(get("ncells_embedding_ldos"))
    with _explain_singular_embedding():
        (x,y,d) = eb.ldos(nsuper=ns,energy=e,delta=delta)
    np.savetxt("LDOS.OUT",np.array([x,y,d]).T)
    execute_script("ql-ldos --input LDOS.OUT")


def get_embedding_ldos_sweep(h,window):
    """Embed the impurity matrix and compute/plot a multi-energy LDOS sweep -
    shared by impurity_embedding/ribbon_embedding"""
    get = window.get
    vintra = get_impurity_matrix(h,window)
    ns0 = int(get("nsuper_impurity")) # supercell of the impurity
    eb = embedding.Embedding(h,m=vintra,nsuper=ns0)
    ewin = get("energy_window_embedding_ldos_sweep") # energy
    ne = int(get("num_energies_embedding_ldos_sweep")) # energy
    es = np.linspace(-ewin,ewin,ne,endpoint=True) # number of energies
    delta = get("delta_embedding_ldos_sweep") # energy
    ns = int(get("ncells_embedding_ldos_sweep"))
    with _explain_singular_embedding():
        eb.multildos(es=es,delta=delta,nsuper=ns) # compute
    execute_script("ql-multildos ")


def select_impurity_sites(g,window):
    """Launch the atom-picker for impurity sites on geometry g - shared by
    impurity_embedding/ribbon_embedding"""
    n = int(window.get("nsuper_impurity")) # supercell for the impurities
    g = g.supercell(n) # supercell
    np.savetxt("POSITIONS_PP.OUT",np.array(g.r)) # write in file
    # select the sites
    execute_script("ql-select-atoms-geometry  --input POSITIONS_PP.OUT --output IMPURITY_SITES.OUT --initially_selected \"0\"  --caption \" Sites with impurities\"")




def pickup_hamiltonian(qtwrap,initialize,do_scf=False,solve=None):
    """Return the working Hamiltonian: if do_scf is enabled for this mode
    and the SCF switch (scfterms.py's "do_scf") is on, (re)run the SCF
    solve first unless the last solution belongs to the parameters the page
    shows now (scf_is_current()), then return the saved mean-field result -
    so the user doesn't have to remember to click "Solve SCF" by hand every
    time a term changes. Otherwise build fresh every time, as before.

    `solve` is the mode's own zero-arg "Solve SCF" button handler (it calls
    initialize() itself), so an automatic solve runs the exact same code a
    manual click would, which matters for 2d.py/3d.py: their solve_scf()
    differs from this file's (tol, identify_symmetry_breaking). Falls back
    to this file's own solve_scf() if not given."""
    if do_scf and qtwrap.is_checked("do_scf"):
        if not scf_is_current(qtwrap):
            if solve is None: solve = lambda: solve_scf(initialize(),qtwrap)
            run_scf(qtwrap,solve)
        return hamiltonians.load() # load the Hamiltonian
    return initialize() # generate from scratch



# Button name -> common.get_*(h,window) routine, for the handlers whose
# body is nothing but "h = pickup_hamiltonian(); common.get_X(h,qtwrap)"
# in every mode that uses them. wire_standard_signals() below only wires
# a button through this table when the mode hasn't supplied its own
# implementation in extra={}, so modes with a genuinely different
# calculation behind the same button name (e.g. 3d/hybridribbon's
# show_berry1d, which reads different UI fields) are unaffected.
STANDARD_HANDLERS = {
    "show_bands": get_bands,
    "show_dos": get_dos,
    "show_kdos": get_kdos,
    "show_dosbands": get_kdos_bands,
    "show_iets_qdos": get_iets_qdos,
    "show_iets_ldos": get_iets_ldos,
    "show_berry1d": get_berry1d,
    "show_berry2d": get_berry2d,
    "show_z2": get_z2,
    "show_chern": get_chern,
    "show_fermi_surface": get_fermi_surface,
    "show_qpi": get_qpi,
    "show_multildos": get_multildos,
    "show_site_dos": get_site_dos, # ED by default; overridden to KPM in extra={} for huge_0d/tbg/hofstader1d
}


def wire_standard_signals(qtwrap,pickup_hamiltonian,extra=None):
    """Build a signals dict for window.connect_clicks(): every button
    listed in STANDARD_HANDLERS that exists on this window is wired to
    the matching common.get_*(h,qtwrap) routine, using the mode's own
    pickup_hamiltonian to build h. extra (mode-specific handlers, e.g.
    get_geometry-dependent ones or a button with non-standard behavior)
    is applied last and always wins over the standard wiring."""
    signals = dict()
    for name,fn in STANDARD_HANDLERS.items():
        if hasattr(qtwrap.form,name):
            signals[name] = (lambda fn=fn: fn(pickup_hamiltonian(),qtwrap))
    if extra: signals.update(extra)
    if "solve_scf" in signals: # remember what the solution was solved for
        solve = signals["solve_scf"]
        signals["solve_scf"] = lambda: run_scf(qtwrap,solve)
    return signals


def finalize_page(qtwrap,window,signals,inipath,robust=True,formula_aliases=None):
    """Standard <mode>.py footer, called once signals is fully built:
    create this page's own scratch folder, wire the shared Save/Load
    Results buttons (every mode calls save_state/load_state identically -
    only wired if this page actually has those buttons), set the
    Hamiltonian-term formulas/tooltips, and connect every button. Every
    mode used to repeat this sequence by hand, byte-for-byte identical
    apart from `robust`.

    `inipath` is the directory the mode was launched from - callers must
    capture it themselves with os.getcwd() *before* calling this (the
    create_folder() below chdirs away from it), since a few modes also
    display it directly (e.g. impurity_embedding's info_tab) and so
    already keep their own copy rather than reading it back out of here.

    `formula_aliases` ({field name: term}) is for a page whose field carries
    a shared term name but means another term, see set_formulas()."""
    folder = create_folder()
    window.scratch_dir = folder # so qtwrap.connect_clicks() can restore this page's cwd before each handler runs
    tmppath = os.getcwd() # get the initial directory
    signals = dict(signals)
    if hasattr(window,"save_results"):
        signals.setdefault("save_results",lambda: save_state(inipath,tmppath,window))
    if hasattr(window,"load_results"):
        signals.setdefault("load_results",lambda: load_state(inipath,tmppath,window))
    set_formulas(qtwrap,aliases=formula_aliases) # Hamiltonian-term formula images + tooltips
    window.connect_clicks(signals,robust=robust)
    set_button_tooltips(qtwrap) # hover tooltips on the calculation buttons
    set_calculation_formulas(qtwrap) # formula images on the calculation buttons
    set_param_tooltips(qtwrap) # hover tooltips on the other form fields



def select_atoms_removal(get_geometry,script="ql-remove-atoms-geometry"):
    """Write the unmodified geometry and launch the picker script so the
    user can build REMOVE_ATOMS.INFO for modify_geometry to consume"""
    g = get_geometry(modify=False) # get the unmodified geometry
    g.write() # write geometry
    execute_script(script)



def write_unit_cell(g):
    """Write g's lattice vectors to CELL.OUT, before any --nsuper repetition
    is applied for the on-screen view. The ql-structure-* scripts read this
    (alongside DIMENSIONALITY.OUT, written the same way) to outline the
    primitive unit cell on top of the (possibly enlarged) plotted structure."""
    from pyqula.geometrytk.write import write_lattice
    write_lattice(g,output_file="CELL.OUT")


def _write_and_plot_structure(qtwrap,get_geometry,script):
    """geometry->CELL.OUT->supercell->POSITIONS.OUT->script sequence shared
    by show_structure()/show_structure_3d() below - only the plotting
    `script` itself ever differs between modes (or between the 2D/3D view
    of the same mode)."""
    g = get_geometry() # get the geometry
    write_unit_cell(g) # primitive cell, before the --nsuper repetition
    nsuper = int(qtwrap.get("nsuper_struct"))
    g = g.supercell(nsuper)
    g.write()
    execute_script(script)


def show_structure(qtwrap,get_geometry,script="ql-structure-bond --input POSITIONS.OUT"):
    """Show the lattice of the system"""
    _write_and_plot_structure(qtwrap,get_geometry,script)


def show_structure_3d(qtwrap,get_geometry,script="ql-structure3d POSITIONS.OUT"):
    """Show the lattice of the system in 3D"""
    _write_and_plot_structure(qtwrap,get_geometry,script)



_pool_folder = None # the folder the live pool of workers was forked in


def check_parallel(qtwrap):
  """Set pyqula's core count from the shell-wide serial/parallel switch
  (see qtwrap.set_parallel_execution) - a single process-wide setting
  shared by every mode, rather than a per-mode widget. Called before every
  handler (qtwrap._with_own_scratch_dir()). Goes
  through parallel.set_cores() in both directions: writing parallel.cores=1
  left the pool of worker processes alive, and pyqula kept using it after
  the switch was turned off. A pool that already has the right size is kept,
  unless it was forked in the scratch folder of another page."""
  global _pool_folder
  n = os.cpu_count() if qtwrap.is_parallel_execution() else 1
  if n==parallel.cores and (n==1 or _pool_folder==os.getcwd()): return
  parallel.set_cores(n)
  _pool_folder = os.getcwd()



def set_colormaps(form,name,cs=[]):
    """Add the different colormaps to a combox"""
    try: cb = getattr(form,name)
    except: 
     #   print("Combobox",name,"not found")
        return
    cb.clear() # clear the items
    cb.addItems(cs)


def generate_hamiltonian(window,g=None):
    """Generate the Hamiltonian taking as input the geometry"""
    if g is None: raise ValueError("generate_hamiltonian() needs a geometry (g=...)")
    get = window.get # function
    get_array = window.get_array # function
    has_spin = hamiltoniantype.wants_spin(window)
    h = g.get_hamiltonian(has_spin=has_spin,tij=get_array("hoppings"))
    ts = get_array("hoppings")
    if has_spin: # exchange/kanemele/anti_kane_mele/rashba/antiferromagnetism
        # all unconditionally call turn_spinful() themselves before even
        # looking at the value passed in - see hamiltoniantype.py's
        # docstring - so these must be skipped outright for "Spinless",
        # not just called with a zero-ish value
        h.add_exchange(get_array("exchange")) # Zeeman fields
        h.add_rashba(get("rashba"))  # Rashba field
        latticeterms.add_staggered_term(h,"mAF",get("mAF"),window.getbox("lattice"))  # AF order
        latticeterms.add_lattice_term(h,"kanemele",get("kanemele"),window.getbox("lattice")) # intrinsic SOC
        latticeterms.add_lattice_term(h,"antikanemele",get("antikanemele"),window.getbox("lattice"))
    latticeterms.add_staggered_term(h,"mAB",get("mAB"),window.getbox("lattice"))  # sublattice imbalance
    h.shift_fermi(get("fermi")) # shift fermi energy
    latticeterms.add_lattice_term(h,"haldane",get("haldane"),window.getbox("lattice")) # intrinsic SOC
    latticeterms.add_lattice_term(h,"antihaldane",get("antihaldane"),window.getbox("lattice"))
    if hamiltoniantype.wants_nambu(window):
        h.setup_nambu_spinor() # establish the BdG structure even if
                                # swave/pwave are both left at zero
        if np.abs(get("swave"))>0.0: h.add_swave(get("swave")) # add term
        p = get_array("pwave")
        if np.sum(np.abs(p))>0.0:
            h.add_pairing(d=get_array("pwave"),mode="triplet",delta=1.0)
    h.turn_dense()
    return h


from .labels import set_labels


from .termtooltips import TERM_TOOLTIPS, BUTTON_TOOLTIPS, PARAM_TOOLTIPS, CALC_FORMULAS
from . import termhighlight


def set_button_tooltips(qtwrap):
    """Set a hover tooltip on every calculation PushButton this mode's page
    has, from the shared BUTTON_TOOLTIPS registry (silently skipped for a
    button name this page doesn't have - same convention as set_formulas()
    below) - but only if that button doesn't already carry a more specific,
    hand-authored tooltip set in interface.ui (e.g. huge_0d's show_lattice:
    "Show the geometry created", show_potential: "This shows in which atoms
    the edge potential is added"). Without this check, a human editing a
    button's tooltip in Designer - interface.ui is "the only file a human
    normally edits with a GUI tool" per CLAUDE.md - would see their edit
    silently discarded the next time this page is built, replaced by the
    generic BUTTON_TOOLTIPS text."""
    form = qtwrap.form
    for name, tip in BUTTON_TOOLTIPS.items():
        widget = form.findChild(QtWidgets.QWidget,name)
        if widget is None or widget.toolTip(): continue
        qtwrap.set_tooltip(name, tip)


def set_param_tooltips(qtwrap):
    """Set a hover tooltip on every other form field (a LineEdit/ComboBox/
    CheckBox/RadioButton that isn't a Hamiltonian term or a calculation
    button) this mode's page has, from the shared PARAM_TOOLTIPS registry -
    same skip-if-already-tooltipped convention as set_button_tooltips()
    above, so a hand-authored interface.ui tooltip (or one set by
    scfterms.py/hybridparts.py) is never overwritten."""
    form = qtwrap.form
    for name, tip in PARAM_TOOLTIPS.items():
        widget = form.findChild(QtWidgets.QWidget,name)
        if widget is None or widget.toolTip(): continue
        qtwrap.set_tooltip(name, tip)


# Term-formula PNGs (interface-pyqt/logos/*.png) are matplotlib mathtext
# renders sharing one fontsize per category (single-particle vs mean-field,
# see b070996/5ddad28) at a fixed dpi, so within a category every image's
# glyphs are the same absolute pixel size - only each formula's own
# vertical stacking (deep sub/superscripts, exponentials) makes its canvas
# taller or shorter. Passing `scale=` to qtwrap.set_logo() (a fixed
# multiplier on native pixel size, not a fit-into-box) preserves that: every
# formula in a category ends up with the same glyph size on screen,
# regardless of how much taller one canvas is than another. Fitting into a
# fixed WxH box instead (the old convention) shrinks a taller-canvas
# formula's glyphs more than a shorter one's, even though both were
# rendered at the identical source fontsize - that's what made
# multilayergraphene's "Interlayer hopping"/"Inplane B field" formulas read
# smaller than "Fermi energy" next to them. These two constants are
# calibrated to the average native canvas height of each category's PNGs
# (as of this fix) so the two categories keep landing close to their prior
# ~30px/~50px on-screen height - recalibrate (divide the target height by
# the new average native canvas height) if the logos/*.png set is
# regenerated at a different source fontsize/dpi.
FORMULA_SCALE_SINGLE_PARTICLE = 30/215.8
FORMULA_SCALE_MEANFIELD = 50/315.0
# calc_*.png (calculation-button formulas, tools/gen_calc_formula_logos.py)
# are their own third category - one script, one fontsize=34/dpi=200 for
# all of them - calibrated the same way against their average native
# canvas height.
FORMULA_SCALE_CALC = 40/151.6


def _ensure_formula_image(qtwrap, term):
    """Make sure this page has a "<term>_image" label between the
    "<term>" field and its descriptive label (shifting the field one grid
    column to the right to make room), if interface.ui didn't already
    define one - so modes whose .ui predates the formula-image convention
    (e.g. 2dslab/3d/multilayergraphene/hofstader1d/tbg/tmdc) get it
    automatically just by calling set_formulas(), with no per-mode .ui
    edits needed. Positioned to match where Designer already places the
    image for modes that pre-date this helper (0d/1d/2d/heavyfermion/
    impurity_embedding: label, image, field, left to right) rather than
    after the field - an earlier version of this function put new images
    after the field instead, which looked inconsistent (formula on the
    "wrong" side) next to those modes. Modes that already have a
    Designer-authored "<term>_image" widget are left alone - set_formulas()
    below still sets its pixmap/tooltip either way."""
    form = qtwrap.form
    image_name = term+"_image"
    if form.findChild(QtWidgets.QWidget,image_name) is not None: return
    field = form.findChild(QtWidgets.QWidget,term)
    if field is None: return
    grid = qtwrap.find_layout_of(field)
    if grid is None: return
    idx = grid.indexOf(field)
    row,col,rowspan,colspan = grid.getItemPosition(idx)
    grid.removeWidget(field)
    grid.addWidget(field,row,col+1,rowspan,colspan)
    image = BodyLabel("",field.parentWidget())
    image.setObjectName(image_name)
    grid.addWidget(image,row,col)
    setattr(form,image_name,image)
    # inherit the field's current shown/hidden state - if latticeterms.py
    # already hid this term's field (e.g. Haldane/Kane-Mele on a
    # non-honeycomb lattice) before set_formulas() ran, a freshly-created
    # image defaults to visible and would otherwise show a lone formula
    # next to a hidden, blank row. Later lattice changes stay in sync via
    # latticeterms.py's own "_image" name matching, now that this widget
    # exists and is registered on `form`.
    image.setVisible(not field.isHidden())


# Fields that sit in the same term-block grid as formula'd terms, but have
# no formula of their own - either because they're a companion parameter
# already depicted inside a sibling term's formula (inplaneb_phi is the
# phase phi already shown in inplaneb.png's e^{i...(Delta x sin phi -
# Delta y cos phi)}), or some other reason a term-shaped field doesn't get
# a "<name>_image". Without this, _ensure_formula_image() shifts every
# *other* row's field to column 2 to make room for its image, leaving a
# field listed here as the only row still at column 1 - visually orphaned,
# sitting where the row above/below it shows a formula. See
# _ensure_alignment_spacer()'s docstring below. (2dslab/tbg/
# multilayergraphene all share this exact inplaneb/inplaneb_phi pairing.)
ALIGNMENT_ONLY_FIELDS = ["inplaneb_phi"]


def _ensure_alignment_spacer(qtwrap, field_name):
    """Shift `field_name`'s field one grid column to the right, inserting
    an empty spacer label in the column it vacates - the alignment-only
    half of what _ensure_formula_image() does above, for a field in
    ALIGNMENT_ONLY_FIELDS that has no formula of its own to place there.
    A no-op if the field doesn't exist on this page, or was already
    shifted (idempotent, same convention as _ensure_formula_image())."""
    form = qtwrap.form
    field = form.findChild(QtWidgets.QWidget,field_name)
    if field is None: return
    spacer_name = field_name+"_spacer"
    if form.findChild(QtWidgets.QWidget,spacer_name) is not None: return
    grid = qtwrap.find_layout_of(field)
    if grid is None: return
    idx = grid.indexOf(field)
    row,col,rowspan,colspan = grid.getItemPosition(idx)
    grid.removeWidget(field)
    grid.addWidget(field,row,col+1,rowspan,colspan)
    spacer = BodyLabel("",field.parentWidget())
    spacer.setObjectName(spacer_name)
    grid.addWidget(spacer,row,col)
    setattr(form,spacer_name,spacer)
    spacer.setVisible(not field.isHidden())


def set_formulas(qtwrap,aliases=None):
    """Set all the formulas and their physics tooltips in the interface.
    `aliases` ({field name: term}) names a field whose name is a shared term
    but that means another one on this page: it gets that term's tooltip,
    and no formula image of the term its name suggests (heavyfermion's
    "exchange" field is the hopping of the localized band, "kexchange")."""
    aliases = aliases or {}
    terms = ["hopping","fermi","exchange","haldane","kanemele"]
    terms += ["antihaldane","antikanemele","mAB","mAF","swave","pwave"]
    terms += ["rashba","kondo","kexchange"]
    terms += ["exchange_impurity","fermi_impurity"]
    terms += ["crystalfield","peierls","inplaneb","interlayer","tinter","ti"]
    terms += ["interlayer_bias","ising_SOC","cdw","strain","spiral_exchange"]
    # mean-field (many-body) terms: scfterms.py narrows their number field
    # to give the formula column the room, so render these into a larger
    # scale than the single-particle terms above
    meanfield_terms = ["U","V1","V2","J1","J2","J3"]
    form = qtwrap.form
    for name in ALIGNMENT_ONLY_FIELDS: _ensure_alignment_spacer(qtwrap,name)
    for field,t in aliases.items(): # the field takes its real term's tooltip
        tip = TERM_TOOLTIPS.get(t)
        if tip is not None: qtwrap.set_tooltip(field,tip)
        widget = termhighlight.find_term_field(qtwrap.form,field)
        if widget is not None: termhighlight.wire_highlight(widget) # as any term
    for t in terms + meanfield_terms:
        if t in aliases: continue # that field means another term here
        scale = FORMULA_SCALE_MEANFIELD if t in meanfield_terms else FORMULA_SCALE_SINGLE_PARTICLE
        if t not in meanfield_terms: _ensure_formula_image(qtwrap,t) # meanfield
             # images are placed by scfterms.build() itself (images=True)
        if form.findChild(QtWidgets.QWidget,t+"_image") is None: continue
        qtwrap.set_logo(t+"_image",t+".png",scale=scale)
        tip = TERM_TOOLTIPS.get(t)
        if tip is not None:
            qtwrap.set_tooltip(t,tip)
            qtwrap.set_tooltip(t+"_image",tip)
        if t not in meanfield_terms: # meanfield fields wire their own
            # highlight in scfterms.py, where the field is already known
            # directly rather than looked up by (possibly mismatched) name
            field = termhighlight.find_term_field(form,t)
            if field is not None: termhighlight.wire_highlight(field)


def _insert_grid_row_below(layout, row, col, colspan, image):
    """Open a new, empty grid row directly below `row` (shifting every
    existing item currently at that row or below down by one) and place
    `image` there, spanning the same columns as the button it documents,
    centered within that span (see set_calculation_formulas())."""
    shifted = []
    for idx in range(layout.count()-1, -1, -1):
        r,c,rs,cs = layout.getItemPosition(idx)
        if r >= row:
            item = layout.takeAt(idx)
            shifted.append((item,r+1,c,rs,cs))
    for item,r,c,rs,cs in shifted:
        w = item.widget()
        if w is not None: layout.addWidget(w,r,c,rs,cs)
        else:
            l = item.layout()
            if l is not None: layout.addLayout(l,r,c,rs,cs)
    layout.addWidget(image,row,col,1,colspan,Qt.AlignHCenter)


def _move_params_above_buttons(layout, calc_button_names):
    """Reorder `layout`'s rows so every "plain parameter" row (a number
    field, combobox, or a nested grid of them) ends up above every row
    that holds one of this page's calculation buttons, preserving the
    relative order within each of those two groups - interface.ui was
    never consistent about which came first (e.g. the Bands tab puts
    show_bands at row 0 with its Operator/kpoints fields below it at row
    1, while the DOS tab already puts its parameter grid first and
    show_dos last), and the button should always read second-to-last with
    its formula (added right after, by _ensure_button_formula_image())
    truly last. A no-op if the layout is already in that order, or holds
    no rows of one kind (e.g. a button-only grid like 2d's "Topology 2D"
    tab, where every row is a button row sharing that tab with a *sibling*
    grid of Operator/kpoints in a different grid layout entirely - nothing
    to reorder there, and the buttons' relative order must stay intact).
    Assumes every row has rowspan 1, true of every calculation button's
    grid across the app currently."""
    entries = [] # (row,col,rowspan,colspan,item)
    for idx in range(layout.count()):
        r,c,rs,cs = layout.getItemPosition(idx)
        entries.append((r,c,rs,cs,layout.itemAt(idx)))
    button_rows = set()
    for r,c,rs,cs,item in entries:
        w = item.widget()
        if w is not None and w.objectName() in calc_button_names:
            button_rows.add(r)
    all_rows = set(r for r,c,rs,cs,item in entries)
    param_rows = all_rows - button_rows
    if not param_rows or not button_rows: return
    if max(param_rows) < min(button_rows): return # already in order
    for idx in range(layout.count()-1, -1, -1): layout.takeAt(idx)
    new_row = {}
    nr = 0
    for r in sorted(param_rows): new_row[r] = nr; nr += 1
    for r in sorted(button_rows): new_row[r] = nr; nr += 1
    for r,c,rs,cs,item in entries:
        target = new_row[r]
        w = item.widget()
        if w is not None: layout.addWidget(w,target,c,rs,cs)
        else:
            l = item.layout()
            if l is not None: layout.addLayout(l,target,c,rs,cs)


def _ensure_button_formula_image(qtwrap, button_name, formula_rows):
    """Make sure this page has a "<button_name>_formula" label directly
    below the named calculation PushButton, creating it on the fly - the
    calculation analog of _ensure_formula_image() above, but for buttons
    rather than term fields. A button has no Designer-authored image
    widget to reuse (unlike a term field, no mode predates this
    convention), so this always creates one. Unlike a term field, a
    button isn't reliably inside a QGridLayout (see find_any_layout_of()'s
    docstring), so this branches on the actual layout type: in a grid, it
    opens a new row directly below the button's row (shifting later rows
    down) rather than placing the formula beside the button, so every
    formula reads consistently below its button rather than some beside
    and some below depending on whether a neighboring cell happened to be
    free. By the time this runs, set_calculation_formulas() has already
    called _move_params_above_buttons() on this same grid, so "directly
    below the button" already means "at the true bottom of the tab" - see
    that function's docstring. Several buttons often share one grid row
    (e.g. 2d's "Topology 2D" tab has show_chern/show_z2/show_berry2d/
    show_berry1d side by side) - `formula_rows` (a dict scoped to one
    set_calculation_formulas() call) remembers the new row already opened
    for a given (layout,row) so those buttons' formulas land together in
    the one shared new row, at their own button's column, instead of each
    button's insertion re-shifting the grid and scattering the formulas at
    different depths. In a box layout (QVBoxLayout - every calculation
    button that isn't in a QGridLayout is in one, never a QHBoxLayout,
    checked across every mode's interface.ui), inserting right after the
    button's own item already stacks the image below it with no extra
    work, and every such box-layout tab already puts its parameter grid
    before the button in interface.ui, so no reordering is needed there
    either."""
    form = qtwrap.form
    image_name = button_name+"_formula"
    if form.findChild(QtWidgets.QWidget,image_name) is not None: return
    button = form.findChild(QtWidgets.QWidget,button_name)
    if button is None: return
    layout = qtwrap.find_any_layout_of(button)
    if layout is None: return
    image = BodyLabel("",button.parentWidget())
    image.setObjectName(image_name)
    if isinstance(layout,QtWidgets.QGridLayout):
        idx = layout.indexOf(button)
        row,col,rowspan,colspan = layout.getItemPosition(idx)
        key = (id(layout),row)
        target_row = formula_rows.get(key)
        if target_row is None:
            target_row = row+rowspan
            _insert_grid_row_below(layout,target_row,col,colspan,image)
            formula_rows[key] = target_row
        else:
            layout.addWidget(image,target_row,col,1,colspan,Qt.AlignHCenter)
    else: # QBoxLayout (vertical - see docstring)
        idx = layout.indexOf(button)
        layout.insertWidget(idx+1,image,0,Qt.AlignHCenter)
    setattr(form,image_name,image)


def set_calculation_formulas(qtwrap):
    """Set a formula image below every calculation button this page has,
    for every button name present in CALC_FORMULAS (silently skipped
    otherwise - same convention as set_formulas()/set_button_tooltips()).
    Several button names share the same formula key (e.g. every kind of
    LDOS button), so the same PNG is reused across them rather than
    re-rendered - see CALC_FORMULAS's docstring in termtooltips.py. First
    reorders each distinct grid layout that holds a calculation button so
    its parameter rows sit above the button row(s) - see
    _move_params_above_buttons() - so the button always reads
    second-to-last and its formula (centered) truly last."""
    form = qtwrap.form
    calc_button_names = set(CALC_FORMULAS.keys())
    reflowed = set()
    for name in CALC_FORMULAS:
        button = form.findChild(QtWidgets.QWidget,name)
        if button is None: continue
        layout = qtwrap.find_any_layout_of(button)
        if layout is None or not isinstance(layout,QtWidgets.QGridLayout): continue
        if id(layout) in reflowed: continue
        reflowed.add(id(layout))
        _move_params_above_buttons(layout,calc_button_names)
    formula_rows = {} # (id(grid layout),source row) -> already-opened new
                       # row below it, shared by buttons in the same row
    for name,key in CALC_FORMULAS.items():
        if form.findChild(QtWidgets.QWidget,name) is None: continue
        _ensure_button_formula_image(qtwrap,name,formula_rows)
        qtwrap.set_logo(name+"_formula","calc_"+key+".png",scale=FORMULA_SCALE_CALC)
        tip = BUTTON_TOOLTIPS.get(name)
        if tip is not None: qtwrap.set_tooltip(name+"_formula",tip)








def initialize(window):
    """Do various initializations"""
    cs = ["RGB","hot","inferno","plasma","bwr","rainbow","gnuplot"]
    set_colormaps(window.form,"bands_colormap",cs=cs) # set the bands
    # scf_initialization is populated by latticeterms.py instead (exactly
    # the guess modes matching a term this mode/lattice combination
    # actually has, plus "random" - see latticeterms._scf_guess_items())
    window.set_combobox("bands_color",OPERATOR_LIST)
    # fs_operator is deliberately NOT populated here: heavyfermion (which
    # calls this initialize()) keeps its own hand-authored fs_operator item
    # list (dispersive_electrons/kondo_sites/None) - overwriting it with
    # OPERATOR_LIST here would clobber that. 2d.py, the only
    # other mode with this field, populates it itself - see
    # latticeterms.py's RESTRICTED_TERMS docstring.
    window.set_combobox("operator_kdos",OPERATOR_LIST)










