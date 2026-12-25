# Running a calculation

In this page we will see what happens between a click on a calculation
button and the plot that opens, and what to do when something goes wrong.

## What happens on a click

A calculation button, such as **Show bands** or **Show DOS**, does three
things in order. It builds the geometry and the Hamiltonian from the values
in the page at that moment. If the mean-field switch is on, it solves or
reuses the self-consistent mean field, see
[Self-consistent mean field](scf.md). Then it computes the quantity and
opens a plot of it in its own window.

While this runs, the status line at the bottom of the page shows
"Computing..." with a moving progress bar. The window stays responsive, so
you can look at other tabs and other modes in the meantime. The plot window
is a separate program. You can keep it open next to the main window, and
open several plots side by side for comparison.

Note that a plot is a picture of one calculation. Changing a parameter
afterwards does not change a plot that is already open. It only affects the
next click.

Every click runs in a working folder that belongs to the page, so two modes
never mix their results. This folder is in the temporary folder of your
system, with a name that starts with `ql-tmp-`. It is not a place to keep
results, see [Saving your work](saving.md). The folder of a page where
nothing was computed is removed when the application closes. The others stay
until your system cleans its temporary folder.

## One calculation at a time

Only one calculation runs at a time in the whole application, even across
different modes. If you click a button while another calculation is still
running, a "Please wait" message appears and nothing starts. Wait until the
progress bar stops and click again. For the same reason, opening a mode for
the first time while a calculation runs shows its page only once the
calculation is done.

**Cancel calculation**, at the bottom of the sidebar, stops a running
calculation outright. For now this works for **Solve SCF** in the Ribbons
mode. For anything else it shows "Nothing to cancel" and does nothing. A
cancelled calculation leaves no partial result behind, so the next click
starts clean.

**Parallel execution**, also at the bottom of the sidebar, chooses between
one CPU core (off, the default) and all the cores of the machine (on). It is
one switch for the whole application, and it acts on the next calculation,
with no restart. Leave it off on a shared machine. Turn it on for a large
k-mesh or a large geometry when the machine is yours.

## When something goes wrong

Three messages say that something went wrong, all shown at the top of the
window. They are visible even when the application was started from a desktop icon with
no terminal.

- **Invalid value**: a field holds text that is not a number, or not a valid
  expression. The calculation still runs, with the default value of that
  field, and the field is reset to it. Check the field the message names.
  In Ribbons, Solve SCF shows this message once the loop has finished, and the
  field keeps its text.
- **Calculation failed**: the calculation stopped with an error. The message
  shows the last line of the error, which in most cases names the problem.
  Common causes are a combination pyqula rejects, such as an empty geometry
  after removing too many atoms, or a k-mesh too large for the dimension.
  Note that the number of k-points is per direction, so $100$ is $10^4$
  points in two dimensions and $10^6$ in three.
- **SCF not converged**: the mean-field loop stopped at its iteration limit,
  or pyqula found a cause that more iterations cannot fix and the message
  quotes it, and the results use its last iteration. This one stays until you close it,
  see [Self-consistent mean field](scf.md).

## When a plot does not open

The calculation can finish and the plot still not appear. This happens most
often with the 3D views, such as Show structure 3D and the 3D magnetization.
They are the only ones that need a working OpenGL graphics stack and the
optional PyVista package. Every plot writes a log of its own messages, a
file named after the plotting script with the ending `.log`, in the working
folder of the page. Two ways to read it:

- Press **Save results** right after the failed plot, see
  [Saving your work](saving.md). The log is copied with the other results,
  next to where you started the application.
- Open the temporary folder of your system and look in the most recently
  changed folder whose name starts with `ql-tmp-`.

The last lines of the log say why the plot did not open. If PyVista is
missing, running `python install.py` again installs it.
