"""
MayLang - Natural Narrative Programming Language

Write code the way you think. Ship faster. Never accumulate tech debt.
"""

__version__ = "0.1.0"
__author__ = "MayLang Contributors"
__license__ = "MIT"

from maylang.parser import Parser
from maylang.ai import AIEngine
from maylang.codegen import PythonGenerator

__all__ = ["Parser", "AIEngine", "PythonGenerator", "__version__"]
