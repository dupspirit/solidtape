"""Lightweight Python data validation and conversion."""

from __future__ import annotations

from enum import IntFlag

from solidtape.casting._core import (
    _RULE_DEFS,
    Caster,
    ValidationError,
    cast,
    set_compiler,
    set_rule_type,
    validate,
)
from solidtape.casting.constraints import (
    Ge,
    Gt,
    Le,
    Lt,
    MaxLen,
    MinLen,
    Pattern,
    Predicate,
)
from solidtape.casting.spec import compile_spec

Rule = IntFlag("Rule", _RULE_DEFS)

set_compiler(compile_spec)
set_rule_type(Rule)

__all__ = [
    "Caster",
    "Rule",
    "ValidationError",
    "MinLen",
    "MaxLen",
    "Gt",
    "Ge",
    "Lt",
    "Le",
    "Pattern",
    "Predicate",
    "validate",
    "cast",
]
