import pytest
from hypothesis import given, strategies as st

import calc


scores = st.integers(0, 100)
grades = ("F", "D", "C", "B", "A")


@given(scores)
def test_grade_is_in_valid_set(score):
    assert calc.letter_grade(score) in grades


@given(scores, st.integers(0, 100))
def test_grade_never_decreases_as_score_increases(first, second):
    low, high = sorted((first, second))
    assert grades.index(calc.letter_grade(low)) <= grades.index(calc.letter_grade(high))


@given(st.lists(scores, min_size=1, max_size=12))
def test_gpa_matches_average_of_grade_points(values):
    points = [grades.index(calc.letter_grade(score)) for score in values]
    assert calc.gpa(values) == pytest.approx(sum(points) / len(points))


@given(st.floats(min_value=0, max_value=4), st.integers(0, 60))
def test_violation_overrides_scholarship(gpa, credits):
    assert calc.scholarship(gpa, credits, True) == 0


@given(
    st.integers(0, 10), st.integers(0, 40), st.integers(0, 10),
    st.integers(0, 10), st.integers(0, 30),
)
def test_valid_total_stays_within_range(att, lab, quiz1, quiz2, exam):
    assert 0 <= calc.total_score(att, lab, quiz1, quiz2, exam) <= 100


@given(st.integers(-5, 60))
def test_lab_score_must_be_between_zero_and_forty(lab):
    if 0 <= lab <= 40:
        assert calc.total_score(0, lab, 0, 0, 0) == lab
    else:
        with pytest.raises(ValueError):
            calc.total_score(0, lab, 0, 0, 0)
