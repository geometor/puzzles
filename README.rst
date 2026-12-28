GEOMETOR • puzzles
==================

**Visit the Online Archive:** https://geometor.github.io/puzzles/

**Exact symbolic compass-and-straightedge geometry puzzles, zero-trig proofs, and step-by-step video studies.**

Mission
-------

``geometor/puzzles`` is part of the `GEOMETOR Digital Library <https://geometor.com>`_. Grounded in *GEOMETOR Puzzles* (phi ARCHITECT), it solves contemporary geometry puzzles using pure compass-and-straightedge constructions (``geometor.model``), Rational Trigonometry invariants, and zero-float ``SymPy`` algebra—linked directly to classical treatises across the GEOMETOR archive.

Initial Bench (v0.1.0)
----------------------

- **#01 Archimedes' Twin Circles** (*Book of Lemmas*, Prop. 5) — Implicit tangency → crossed ladders synthesis over ``Q(sqrt(2), sqrt(3))``.
- **#02 Median Foot & Tangent Circumcircle** (*#4251*) — End → Start radical axis over pure ``Q``.
- **#03 Two Reflections, Zero π** — Mirror reflection dissection over pure ``Z``.

Repository Contents
-------------------

- ``docsrc/log/`` — Chronological narrative puzzle logs embedding ``1600×900`` proof cards and vector figure links.
- ``docsrc/catalog/`` — Archetype register and cross-corpus overview compiled by `PHOTON publish <https://github.com/photon-platform/publish>`_.
- ``docsrc/_static/figures/`` & ``docsrc/_static/cards/`` — Canonical 5-layer Explorer SVGs and rendered ``1600×900`` dark-mode proof cards.
- ``resources/`` — ``catalog_manifest.json``, ``concordance.json``, and scholarly registries.
- ``src/geometor/puzzles/`` — Reusable helpers (``helpers.py``), proof card builder (``card.py``), batch runner (``render.py``), and exact solutions (``solutions/``).
- ``videos/`` — ``STUDIO.md`` dual-mode video spec and 3-act ``script.scr`` packages (binary masters git-ignored).

Local Build & Verification
--------------------------

.. code-block:: bash

   /home/phi/PROJECTS/geometor/.venv/bin/python -m pytest
   ruff check src tests
   publish build --repo /home/phi/PROJECTS/geometor/puzzles

Part of the GEOMETOR Digital Library
------------------------------------

Explore all **Digital Editions** and **Catalogs** at https://geometor.com/books/.
