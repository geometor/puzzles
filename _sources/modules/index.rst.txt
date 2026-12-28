:navigation: footer
:order: 60
:nav_title: Modules

=======
Modules
=======

API summary for ``geometor.puzzles``:

- :mod:`geometor.puzzles` — Public package interface exporting ``__version__`` and :func:`~geometor.puzzles.app.run`.
- :mod:`geometor.puzzles.app` — Command-line parser (:func:`~geometor.puzzles.app.build_parser`) and entry point (:func:`~geometor.puzzles.app.main`).
- :mod:`geometor.puzzles.catalog` — Typed catalog manifest descriptor (:class:`~geometor.puzzles.catalog.CatalogEntrySpec`), loader (:func:`~geometor.puzzles.catalog.load_catalog_manifest`), and exact-algebra guard (:func:`~geometor.puzzles.catalog.assert_no_floats`).
