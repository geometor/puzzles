=========
changelog
=========

0.1.0 (2026-12-28)
------------------

- Initialized ``geometor.puzzles`` (``catalog`` archetype, Tier 1 shared ``.venv -> ../.venv``) via ``clerk init``.
- Built reusable exact-construction and presentation modules: ``helpers.py`` (zero-float guard, Euclid I.10/I.11 subconstructions, right-angle SVG glyph, ``@puzzle_solution`` registry), ``card.py`` (``1600×900`` dark-mode proof card builder and Studio Chromium capture), and ``render.py`` (batch verifier and asset renderer).
- Seeded and verified three zero-trig, zero-float puzzles with canonical Explorer SVGs, ``1600×900`` proof cards, and narrative ``docsrc/log/`` entries:

  - ``#01`` *Archimedes' Twin Circles of the Arbelos* (*Book of Lemmas*, Prop. 5) over ``Q(sqrt(2), sqrt(3))``.
  - ``#02`` *Median Foot & Tangent Circumcircle* (*#4251*) over pure ``Q``.
  - ``#03`` *Two Reflections, Zero π* (square & adjacent semicircles) over pure ``Z``.

- Populated ``resources/catalog_manifest.json``, ``resources/concordance.json``, ``videos/STUDIO.md``, and starter ``videos/01_archimedes_twin_circles/script.scr``.
- Wired offline local ``intersphinx`` across GEOMETOR sister repositories and verified ``pytest``, ``ruff``, and ``publish build`` with zero warnings.
