# CONFIG FOR AUTODOC2
#
# autodoc2 is a more modern revision of autodoc that allows for MyST-based
# docstrings (among other parsers), one of the key limitations of autodoc. I
# tested the config below and the rendered docs are mostly good (plus some nice
# simplifications to the workflow; no explicit sphinx-apidoc call is needed).
# With this config, the `docs-build` directive can
#
# doc-build:
#   source $(BIN)/activate && make -C doc/ html
#
# and you can write docstrings in a more Markdown-like format. I'm nevertheless
# going to hold off on adoption for now b/c support for other features is
# lacking. For instance, I can't get special handling of parameters/return
# types and descriptions unless I embrace fieldlist style (included below),
# which is not desirable. You can find more discussion for support here:
#
# https://github.com/sphinx-extensions2/sphinx-autodoc2/issues/33
#
# and adjust the pyproject.toml to have something like
#
# doc = [
#     "furo",
#     "myst-parser",
#     "sphinx",
#     "sphinx-autodoc2",
#     "sphinx-togglebutton",
# ]
#
# In any case, it's not particularly popular just yet, little early in
# development from what I can tell.


# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information ------------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "monobiome"
copyright = "2026, Sam Griesemer"
author = "Sam Griesemer"

# -- General configuration ----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "autodoc2",
    "myst_parser",
    # allow viewing source in the HTML pages
    "sphinx.ext.viewcode",
]
# autosummary_generate = True
# autosummary_imported_members = True

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

autodoc2_packages = ["../<package-name>"]
autodoc2_output_dir = "_autoref"
# generates api files in .md rather than .rst
autodoc2_render_plugin = "myst"
autodoc2_docstring_parser_regexes = [(r".*", "myst")]

myst_enable_extensions = ["fieldlist"]

# -- Options for HTML output --------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "furo"
html_static_path = ["_static"]
# html_sidebars = {
#    '**': ['/modules.html'],
# }
