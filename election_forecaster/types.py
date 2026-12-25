"""Minimal immutable types and discriminated unions for the US election forecaster."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, TypeVar

import numpy as np
import numpy.typing as npt

T = TypeVar("T")

FloatArray = npt.NDArray[np.float64]
IntArray = npt.NDArray[np.int64]


@dataclass(frozen=True, slots=True)
class Ok[T]:
    """Successful pipeline result."""

    value: T
    status: Literal["ok"] = "ok"


@dataclass(frozen=True, slots=True)
class Err:
    """Explicit pipeline failure without silent fallback."""

    message: str
    stage: str
    status: Literal["error"] = "error"


Result = Ok[T] | Err
