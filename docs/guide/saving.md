# Saving your work

In this page we will see how to keep the results of a calculation and the
parameters that produced them, and how to bring both back later.

## Why results are not kept by themselves

Every calculation runs in a working folder of the page, in the temporary
folder of the system, see [Running a calculation](running.md). This folder
is not meant to be read by hand, and the operating system can clean it. So
a result we want to keep has to be saved explicitly.

## Saving results

**Save results**, at the bottom of the page in most modes, asks for a folder name, with
`QL_save` as the default. The folder is created in the directory from which
you started Quantum Lattice. It receives two things.

- The parameters: the value of every field, menu and switch of the page.
- The results: the data files of the calculations, and the logs of their
  plots, but only those computed after the last change of a parameter.

What matters is that a save is always consistent. A result computed with
other parameters is not copied, so the files in the folder always belong to
the parameters stored next to them. As a result, the simplest way to work is
to set the parameters, run the calculations you want, and save before
changing anything.

Saving again with the same name replaces the previous save. To compare two
sets of parameters, give each save its own name, for example `QL_save_U2`
and `QL_save_U4`. If the name you type is an existing folder that is not a
save of Quantum Lattice, the application asks before replacing it. A name
with characters that the file system does not accept is refused: the
dialog stays open until the name is changed.

## Loading results

**Load results** lists the saves found in the directory from which you
started Quantum Lattice, the most recent first. Picking one restores every
field, menu and switch of the page, and copies the saved result files back
into the working folder. The saved plots are not opened again, so to see a
result, press its button. In practice this computes it again, with the
restored parameters.

Note that a save belongs to a mode. The parameters are stored by the name of
each field. As a result, loading a save of the Sheets mode into the Ribbons
mode only restores the fields the two pages share. Load a save in the mode that wrote
it.

## Keeping a script instead

A save keeps numbers. To keep a recipe that you can run and change outside
the application, copy the script of the [pyqula code](pyqula-code.md) tab
instead, or as well.
