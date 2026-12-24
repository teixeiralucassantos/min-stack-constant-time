"""A stack supporting `push`, `pop`, `top`, and `get_min` - the
current minimum value - all in O(1), built from scratch via an
auxiliary stack that tracks the running minimum alongside the main
stack, rather than scanning the whole stack whenever the minimum
is needed."""

from __future__ import annotations

__all__ = ["MinStack", "MinStackError"]


class MinStackError(IndexError):
    """Raised when an operation is attempted on an empty stack."""


class MinStack:
    """A stack of integers that also supports `get_min` in O(1).

    A second, auxiliary stack mirrors the main stack one push at a
    time: whenever a value is pushed, the auxiliary stack's new
    top becomes `min(value, auxiliary_stack's current top)` (or
    just `value` if the auxiliary stack was empty) - so the
    auxiliary stack's top is always exactly the minimum of
    everything currently in the main stack. Popping removes from
    both stacks together, which correctly "forgets" the old
    minimum if it was the value being popped, since the auxiliary
    stack's new top reverts to whatever the minimum was before
    that value was pushed.
    """

    def __init__(self) -> None:
        self._values: list[int] = []
        self._minimums: list[int] = []

    def push(self, value: int) -> None:
        self._values.append(value)
        if self._minimums:
            self._minimums.append(min(value, self._minimums[-1]))
        else:
            self._minimums.append(value)

    def pop(self) -> int:
        if not self._values:
            raise MinStackError("pop from an empty stack")
        self._minimums.pop()
        return self._values.pop()

    def top(self) -> int:
        if not self._values:
            raise MinStackError("top from an empty stack")
        return self._values[-1]

    def get_min(self) -> int:
        if not self._minimums:
            raise MinStackError("get_min from an empty stack")
        return self._minimums[-1]

    def is_empty(self) -> bool:
        return not self._values
