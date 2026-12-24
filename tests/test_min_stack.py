import random

import pytest

from min_stack_constant_time import MinStack, MinStackError


class TestMinStack:
    def test_a_classic_push_pop_sequence(self):
        ms = MinStack()
        ms.push(-2)
        ms.push(0)
        ms.push(-3)
        assert ms.get_min() == -3
        assert ms.pop() == -3
        assert ms.top() == 0
        assert ms.get_min() == -2

    def test_the_minimum_updates_correctly_as_the_true_minimum_is_popped(self):
        ms = MinStack()
        ms.push(5)
        ms.push(1)
        ms.push(1)
        assert ms.get_min() == 1
        ms.pop()
        assert ms.get_min() == 1
        ms.pop()
        assert ms.get_min() == 5

    def test_popping_from_an_empty_stack_raises(self):
        with pytest.raises(MinStackError):
            MinStack().pop()

    def test_top_on_an_empty_stack_raises(self):
        with pytest.raises(MinStackError):
            MinStack().top()

    def test_get_min_on_an_empty_stack_raises(self):
        with pytest.raises(MinStackError):
            MinStack().get_min()

    def test_is_empty_reflects_the_stack_state(self):
        ms = MinStack()
        assert ms.is_empty() is True
        ms.push(1)
        assert ms.is_empty() is False
        ms.pop()
        assert ms.is_empty() is True


class TestRandomStressAgainstBuiltinMin:
    def test_many_random_operation_sequences_match_a_plain_list_and_min(self):
        """The core correctness property: the auxiliary-stack
        running-minimum tracking must match Python's own built-in
        min() on a plain list, across many random sequences of
        push/pop/get_min operations."""
        rng = random.Random(1)
        for _ in range(50):
            ms = MinStack()
            reference = []
            for _ in range(100):
                op = rng.random()
                if op < 0.6 or not reference:
                    value = rng.randint(-50, 50)
                    ms.push(value)
                    reference.append(value)
                elif op < 0.85:
                    assert ms.pop() == reference.pop()
                else:
                    assert ms.get_min() == min(reference)
