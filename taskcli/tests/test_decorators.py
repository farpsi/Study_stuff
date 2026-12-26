"""Тесты декораторов (ЛР №12, Часть 2)."""
import pytest

from playlistcli.decorators import log_calls, count_calls, retry


def test_log_calls_returns_result(caplog):
    @log_calls
    def add(a, b):
        return a + b

    with caplog.at_level("DEBUG"):
        result = add(2, 3)
    assert result == 5


def test_count_calls_increments_and_is_independent():
    @count_calls
    def f():
        return 1

    @count_calls
    def g():
        return 2

    f()
    f()
    g()
    assert f.call_count == 2
    assert g.call_count == 1


def test_retry_succeeds_after_failures():
    attempts = {"n": 0}

    @retry(times=3)
    def flaky():
        attempts["n"] += 1
        if attempts["n"] < 3:
            raise ValueError("fail")
        return "ok"

    assert flaky() == "ok"
    assert attempts["n"] == 3


def test_retry_raises_after_all_attempts():
    @retry(times=2)
    def always_fail():
        raise RuntimeError("boom")

    with pytest.raises(RuntimeError, match="boom"):
        always_fail()


def test_functools_wraps_preserves_metadata():
    @log_calls
    def documented(x):
        """Docstring."""
        return x

    assert documented.__name__ == "documented"
    assert documented.__doc__ == "Docstring."