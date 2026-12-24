# min-stack-constant-time

A stack supporting `push`, `pop`, `top`, and `get_min` - the
current minimum value - all in O(1), built entirely from scratch
via an auxiliary stack.

## Decisions worth knowing

- **A second, auxiliary stack mirrors the main stack one push at
  a time**: whenever a value is pushed, the auxiliary stack's new
  top becomes `min(value, auxiliary_stack's current top)` - so the
  auxiliary stack's top is always exactly the minimum of
  everything currently in the main stack, with no scan needed.
- **Popping removes from both stacks together**, which correctly
  "forgets" the old minimum if the popped value was it, since the
  auxiliary stack's new top reverts to whatever the minimum was
  immediately before that value was pushed.
- **The auxiliary stack always has exactly as many entries as the
  main stack** - one minimum snapshot per push - which trades a
  little extra memory (another full stack) for making `get_min`
  truly O(1) rather than O(n).

## Usage

```python
from min_stack_constant_time import MinStack

stack = MinStack()
stack.push(-2)
stack.push(0)
stack.push(-3)
stack.get_min()  # -3
stack.pop()
stack.get_min()  # -2 (the minimum updates after the -3 is popped)
```

## Tests

`pytest` (7 tests) plus an end-to-end demo: a stock-price-
tracking scenario showing the minimum correctly updating after a
pop, empty-stack error cases, and 50 random sequences of
push/pop/get_min operations (100 operations each) matched against
Python's own built-in `min()` on a plain list.

- `test_many_random_operation_sequences_match_a_plain_list_and_min`
  is the strongest available correctness check - confirming the
  auxiliary-stack running-minimum tracking always agrees with
  directly recomputing the minimum, across many random operation
  sequences.

## Known limitations

- Not thread-safe; concurrent push/pop from multiple threads
  would need external locking.
- Uses O(n) extra memory for the auxiliary stack, trading memory
  for making `get_min` O(1) instead of O(n).
