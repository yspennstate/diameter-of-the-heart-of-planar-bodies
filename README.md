# On the diameter of the heart of a planar convex body

Zenodo: [doi:10.5281/zenodo.25565473](https://doi.org/10.5281/zenodo.25565473) (all versions).

Yitzchak Shmalo

The heart of a convex body K, also called its minimal unfolded region, is the set of points that no folding argument can
exclude as a maximum point of the torsion function or of the first Dirichlet eigenfunction. O'Hara asked in 2010 whether
its diameter is at most half the diameter D of K. He, Li, Wu and Xie conjectured in 2026 that the maximum points of the
two functions are at distance at most D/2.

For planar bodies with minimal width M the paper proves both statements, with strict inequality, when D >= 5.2 M and
when D <= 1.0514 M. The second case contains all bodies of constant width. For every planar convex body the diameter of
the heart is at most half the square root of D^2 + 3 M^2. The range between 1.0514 and 5.2 is open.

The proofs are elementary and use reflections only.

## Contents

- `paper.tex`, [`paper.pdf`](paper.pdf): the paper.
- `hexagon_check.py`: floating-point check of the hexagons in Remark 5.2 (Python 3, no packages).
