from dataclasses import dataclass

from glinski._enums import *

from .pieces import *

__all__ = ["MoveCharacter"]


@dataclass
class MoveCharacter:
    subject: Piece | None = None
    target: Piece | None = None
    ep: bool = False

    def is_capture(self) -> bool:
        if self.target is not None:
            return True
        if self.ep:
            return True
        return False
