"""..."""

from __future__ import annotations

__all__: list[str] = ["Player"]

import enum
from typing import Self

from glinski.enum.Color import Color


class Player(enum.IntEnum):
    """..."""

    BLACK = False
    WHITE = True

    def color(self: Self, /) -> Color:
        """..."""
        return Color(float(self.value))

    def invert(self: Self, /) -> Self:
        """..."""
        return type(self)(not self.value)
