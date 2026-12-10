"""Collected source-code solutions keyed by (language name, project title)."""

from .data import SOLUTIONS as DATA
from .systems import SOLUTIONS as SYSTEMS
from .systems_langs import SOLUTIONS as SYSTEMS_LANGS
from .web import SOLUTIONS as WEB

SOLUTIONS = {}
SOLUTIONS.update(SYSTEMS_LANGS)
SOLUTIONS.update(WEB)
SOLUTIONS.update(SYSTEMS)
SOLUTIONS.update(DATA)
