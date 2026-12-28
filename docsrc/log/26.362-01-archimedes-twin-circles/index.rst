:date: 26.362-010000
:author: phi ARCHITECT
:type: log
:categories: puzzle, implicit-tangency
:tags: archimedes, arbelos, twin-circles, compass-and-straightedge, zero-trig, harmonic-mean
:image: /_static/cards/01_archimedes_twin_circles.png
:excerpt: Pure compass-and-straightedge construction of Archimedes' Twin Circles using crossed ladders and zero compass transfers — zero trig, zero floats, verified for all positive radii.

==========================================
#01 — Archimedes' Twin Circles (Zero Trig)
==========================================

.. image:: /_static/cards/01_archimedes_twin_circles.png
   :alt: Archimedes' Twin Circles of the Arbelos — pure compass and straightedge proof card
   :align: center

The Puzzle & Source
-------------------

**Source**: ``#Igor Tigerrr #4252`` (*"three semicircles — prove A = B"*).

Given an outer semicircle on diameter :math:`P_0 P_1` split at :math:`D` into two inner semicircles on :math:`P_0 D` and :math:`D P_1`, erect the perpendicular divider :math:`DC` at :math:`D`. Circles :math:`A` and :math:`B` lie on opposite sides of :math:`DC`, each tangent to :math:`DC`, the outer semicircle, and its adjacent inner semicircle. **Prove** :math:`A = B`.

End → Start Analysis (Zero Trig)
--------------------------------

Working *backward* from an assumed Twin Circle :math:`A` of radius :math:`r`:

* Its center sits distance :math:`r` left of :math:`DC` (:math:`x = -r`), distance :math:`r_1 + r` from inner center :math:`O_1 = (-r_1, 0)`, and distance :math:`R - r = r_1 + r_2 - r` from outer center :math:`O = (r_2 - r_1, 0)`.
* Equating the two expressions for its vertical quadrance :math:`y^2` immediately forces:

.. math::

   (r_1 + r)^2 - (-r + r_1)^2 = (r_1 + r_2 - r)^2 - (-r - (r_2 - r_1))^2
   \implies r = \frac{r_1 r_2}{r_1 + r_2}.

Because :math:`\frac{r_1 r_2}{r_1 + r_2}` is symmetric in :math:`r_1` and :math:`r_2`, circle :math:`B` on the right has the **exact same radius**—with zero trig and zero decimals.

Pure Compass & Straightedge Synthesis (``geometor.model``)
----------------------------------------------------------

Implemented in ``src/geometor/puzzles/solutions/p01_archimedes_twin_circles.py`` with **zero compass transfers**:

1. **Three Semicircles & Zeniths (Euclid I.10)**: Bisect :math:`P_0 D`, :math:`D P_1`, and :math:`P_0 P_1` to draw :math:`\omega_1`, :math:`\omega_2`, and :math:`\omega`, along with vertical zeniths :math:`K_1` and :math:`K_2`.
2. **Perpendicular Divider (Euclid I.11)**: Erect :math:`DC` perpendicular to :math:`P_0 P_1` at :math:`D`.
3. **Crossed-Ladders Key**: Draw :math:`O_1 K_2` and :math:`O_2 K_1`. Both cut :math:`DC` at the exact same point :math:`H` at height :math:`r = \frac{r_1 r_2}{r_1 + r_2}`.
4. **Transfer :math:`r` to the Baseline**: Draw circle :math:`(D; H)` to land :math:`M_A` and :math:`M_B` at exact distance :math:`r` from :math:`D`.
5. **Pinpoint Centers**: Intersect verticals at :math:`M_A, M_B` with arcs :math:`(O_1; M_B)` (radius :math:`r_1 + r`) and :math:`(O_2; M_A)` (radius :math:`r_2 + r`) to construct :math:`A` and :math:`B`.

Exact Symbolic Verification
---------------------------

* **Witness** (:math:`r_1 = 1, r_2 = 2, R = 3` over :math:`\mathbb{Q}(\sqrt{2}, \sqrt{3})`):

  * :math:`H = (0, 2/3)`, :math:`M_A = (-2/3, 0)`, :math:`M_B = (2/3, 0)`
  * :math:`C_A = (-2/3, 2\sqrt{6}/3)`, :math:`C_B = (2/3, 4\sqrt{3}/3)`
  * :math:`r_A = r_B = 2/3` (quadrance :math:`4/9`)
  * All six tangencies verified as single exact ``intersect_2d`` points.

* **Generic L2 Proof** (:math:`\forall r_1, r_2 > 0`): all four inner/outer center-distance tangency equations simplify identically to ``0`` in SymPy.

Classical Lineage & Video Study
-------------------------------

* **Archimedes**: *Book of Lemmas* (*Liber Assumptorum*), Proposition 5 — `GEOMETOR Press edition <https://geometor.github.io/archimedes/book_of_lemmas/prop_05.html>`_ (Archimedes gives a synthetic homothetic/orthocenter proof using Prop. 1 and :math:`\triangle ABK`).
* **Pappus**: *Synagoge* Book IV, Props. 14–18 (`arbelos` & infinite tangent chain).
* **Video Script**: ``videos/01_archimedes_twin_circles/script.scr`` (3-act ``studio`` script ready for dual-format rendering).
* **Vector Figure**: ``docsrc/_static/figures/01_archimedes_twin_circles.svg``
