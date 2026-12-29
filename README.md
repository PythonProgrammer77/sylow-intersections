# Prescribing Sylow intersections in finite groups

This repository gives partial results on [Lisi and Sabatini’s Conjecture A](https://arxiv.org/abs/2505.21222), also Kourovka 21.26.

[Read the paper](https://github.com/PythonProgrammer77/sylow-intersections/blob/main/intersections.pdf) or see **proof.md**.

* For solvable groups with chief factors of dimension at most three, one conjugator gives minimum order simultaneously for all the chosen Sylow intersections. More strongly, the intersections can be required to lie in individually prescribed intersections up to conjugating within each Sylow subgroup.
* Given a nilpotent normal subgroup and a conjugator in the quotient reaching all the normal prime cores, a lift can meet arbitrary prescribed intersection bounds with exact containment.

The proofs are written proposals for independent review. The general conjecture remains open. **check.py** verifies the finite table and independently checks the small affine plane calculation. Run it with standard Python 3 and compare with **check.txt**. The proof includes a direct argument for the plane calculation. Two runs of pdflatex on **intersections.tex** reproduce the PDF.
