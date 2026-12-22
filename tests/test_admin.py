import pytest

from app.admin import evaluate_formula, load_settings, restore_session


def test_formula_allows_arithmetic_on_cost():
    assert evaluate_formula("cost * 1.5 + 2", cost=10) == 17


@pytest.mark.parametrize("expression", ["__import__('os').system('id')", "open('/etc/passwd')", "cost ** 99"])
def test_formula_refuses_anything_else(expression):
    with pytest.raises(ValueError):
        evaluate_formula(expression, cost=1)


def test_settings_and_sessions_are_plain_data():
    assert load_settings("a: 1") == {"a": 1}
    assert restore_session(b'{"user": "alice"}') == {"user": "alice"}
