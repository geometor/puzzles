:date: 26.362-020000
:author: phi ARCHITECT
:type: log
:categories: puzzle, hidden-angle-area
:tags: radical-axis, power-of-a-point, thales-circle, rational-trigonometry, zero-trig
:image: /_static/cards/02_median_foot.png
:excerpt: Working end-to-start reveals OA is tangent to circumcircle (PAB), forcing BP to bisect OA by Power of a Point — every point lands in pure Q^2 with zero trig.

==================================================
#02 — Median Foot & Tangent Circumcircle (Pure Q²)
==================================================

.. image:: /_static/cards/02_median_foot.png
   :alt: Median Foot & Tangent Circumcircle — pure compass and straightedge proof card
   :align: center

The Puzzle & Source
-------------------

**Source**: ``#Igor Tigerrr #4251``.

Given right triangle :math:`OAB` with right angle at :math:`O` and legs :math:`OA = a`, :math:`OB = b`, place interior point :math:`P` such that :math:`\angle OPB = 90^\circ` and :math:`\angle OAP = \angle PBA`. **Prove**:

.. math::

   \operatorname{Area}(\triangle PAB) = \frac{a b^3}{a^2 + 4b^2}.

End → Start Analysis (Radical Axis)
-----------------------------------

Working *backward* from the assumed point :math:`P`:

1. Since :math:`\angle OAP = \angle PBA`, the converse tangent-chord theorem (**Euclid III.32**) makes line :math:`OA` **tangent to circumcircle :math:`(PAB)` at :math:`A`**.
2. Since :math:`\angle OPB = 90^\circ`, :math:`P` lies on the **Thales circle :math:`\omega_{OB}`** on diameter :math:`OB` (**Euclid III.31**), which is **tangent to :math:`OA` at :math:`O`**.
3. Extend :math:`BP` to cut :math:`OA` at :math:`N`. Line :math:`BP` is the **radical axis** of :math:`\omega_{OB}` and :math:`(PAB)`, so by **Euclid III.36** (Power of a Point):

.. math::

   NA^2 = NP \cdot NB = NO^2 \implies N \text{ is the exact midpoint of } OA.

Therefore :math:`P` is simply the foot of the perpendicular from :math:`O` onto median :math:`BN`. Since :math:`\triangle PAB` and :math:`\triangle NAB` share the same altitude from :math:`A` onto :math:`BN`:

.. math::

   \operatorname{Area}(\triangle PAB)
   = \operatorname{Area}(\triangle NAB) \cdot \frac{PB}{NB}
   = \frac{ab}{4} \cdot \frac{OB^2}{BN^2}
   = \frac{ab}{4} \cdot \frac{b^2}{(a/2)^2 + b^2}
   = \frac{a b^3}{a^2 + 4b^2}.

Pure Compass & Straightedge Synthesis (``geometor.model``)
----------------------------------------------------------

Implemented in ``src/geometor/puzzles/solutions/p02_median_foot.py`` over pure :math:`\mathbb{Q}^2`:

1. **Bisect :math:`OA`** (Euclid I.10) to mark midpoint :math:`N`.
2. **Draw median :math:`BN`**, and bisect :math:`OB` to find center :math:`M`.
3. **Intersect :math:`BN` with Thales circle :math:`(M; O)`** (other than :math:`B`) to pinpoint :math:`P` and shaded :math:`\triangle PAB`.
4. **Proof Overlay**: Construct the circumcircle :math:`(PAB)` purely via Euclid I.10/I.11 to verify its exact tangency to :math:`OA` at :math:`A`.

Exact Symbolic Verification
---------------------------

* **Witness** (:math:`a = 2, b = 4`, pure :math:`\mathbb{Q}^2` — zero square roots):

  * :math:`N = (1, 0)`, :math:`M = (0, 2)`, :math:`P = (16/17, 4/17)`, :math:`C_{PAB} = (2, 5/2)`
  * Spread :math:`s(OAP) = s(PBA) = 4/85` (verified via ``ProofMixin.assert_spread_equal``)
  * Power of a Point: :math:`Q(N, P) \cdot Q(N, B) = (1/17) \cdot 17 = 1 = Q(N, A)^2`
  * Tangency: :math:`OA \cap (PAB) = [(2, 0)]`
  * Area: :math:`32/17 = \frac{2 \cdot 4^3}{2^2 + 4 \cdot 4^2}`

* **Generic L2 Proof** (:math:`\forall a, b > 0`): symbolic :math:`P = \left(\frac{2ab^2}{a^2 + 4b^2}, \frac{a^2 b}{a^2 + 4b^2}\right)` satisfies :math:`s(OP, PB) = 1`, :math:`s(OAP) = s(PBA)`, and exact area :math:`\frac{ab^3}{a^2 + 4b^2}`.

Classical Lineage & Assets
--------------------------

* **Euclid**: *Elements* III.31 (Thales), III.32 (tangent-chord), III.36 (Power of a Point).
* **Vector Figure**: ``docsrc/_static/figures/02_median_foot.svg``
