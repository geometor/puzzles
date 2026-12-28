:date: 26.362-030000
:author: phi ARCHITECT
:type: log
:categories: puzzle, curvilinear-area
:tags: dissection, reflection, symmetry, zero-pi, zero-trig, pure-integers
:image: /_static/cards/03_square_semicircles.png
:excerpt: Two mirror reflections across the orthogonal midlines of a 10×10 square fill exactly two quadrants — 50 cm² without ever invoking π or trig.

===================================
#03 — Two Reflections, Zero π (Z²)
===================================

.. image:: /_static/cards/03_square_semicircles.png
   :alt: Two Reflections, Zero Pi — square and adjacent semicircles dissection proof card
   :align: center

The Puzzle & Source
-------------------

**Source**: Classic square-and-semicircles area puzzle.

Two semicircles of diameter ``10 cm`` are inscribed on adjacent sides of a ``10 × 10`` square. **Find the area** of the symmetric difference (the two blue regions outside the central lens).

Zero-π Dissection Proof (Two Reflections)
-----------------------------------------

1. **Bisect all four sides (Euclid I.10)** to split the ``10 × 10`` square into four equal ``5 × 5`` quadrants meeting at center :math:`O = (5, 5)`.
2. **Reflect :math:`S_2` across the vertical midline :math:`x = 5`**: because the top semicircle :math:`\omega_t` is symmetric about :math:`x = 5`, the gold spandrel :math:`S_2` lands identically in the empty top-left corner :math:`S_2'`, completing quadrant :math:`Q_1 + S_2' = 25`.
3. **Reflect :math:`S_1` across the horizontal midline :math:`y = 5`**: because the right semicircle :math:`\omega_r` is symmetric about :math:`y = 5`, the emerald spandrel :math:`S_1` lands identically in the empty bottom-right corner :math:`S_1'`, completing quadrant :math:`Q_2 + S_1' = 25`.

Two full quadrants filled, two empty — **exact half of the square**:

.. math::

   \operatorname{Area} = (Q_1 + S_2') + (Q_2 + S_1') = 2 \cdot \left(\frac{s}{2}\right)^2 = \frac{s^2}{2} = 50\ \text{cm}^2.

*(Cross-check via inclusion-exclusion:* :math:`2\left(\frac{\pi r^2}{2}\right) - 2\left(\frac{\pi r^2}{2} - r^2\right) = 2r^2 = \frac{s^2}{2} = 50` — :math:`\pi` cancels identically.*)*

Pure Compass & Straightedge Synthesis (``geometor.model``)
----------------------------------------------------------

Implemented in ``src/geometor/puzzles/solutions/p03_square_semicircles.py`` over pure :math:`\mathbb{Z}^2`:

* **Euclid I.46**: Construct exact square :math:`ABCD` with vertices :math:`(0,0), (10,0), (10,10), (0,10)`.
* **Euclid I.10**: Construct midpoints :math:`M_b, M_r, M_t, M_l`, orthogonal midlines, and center :math:`O = (5, 5)`.
* **ProofMixin assertions**: Exact perpendicularity, equal side quadrances, orthogonal midlines, and equal semicircle radii.

Exact Symbolic Verification
---------------------------

* **Pure :math:`\mathbb{Z}^2` coordinates**: all nine key points are exact integers; :math:`\omega_t \cap \omega_r = \{(5, 5), (10, 10)\}`.
* **Abstract zero-:math:`\pi` cancellation** (:math:`\forall s > 0`, unknown quarter-circle :math:`Q`): :math:`2(Q + ((s/2)^2 - Q)) = s^2 / 2`.
* **Reflection invariance**: verified algebraically that :math:`R_v: (x, y) \mapsto (s - x, y)` leaves :math:`\omega_t` invariant and :math:`R_h: (x, y) \mapsto (x, s - y)` leaves :math:`\omega_r` invariant.

Classical Lineage & Assets
--------------------------

* **Euclid**: *Elements* I.10 (bisection) and I.46 (construction of a square).
* **Vector Figure**: ``docsrc/_static/figures/03_square_semicircles.svg``
