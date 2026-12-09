import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01, float("-inf"), float("inf")])
def test_letter_grade_rejects_invalid_scores(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100, 90, 80, 70, 60, 50], 14 / 6),
        ([100, 0], 2.0),
        ([59.99], 0.0),
        ([60], 1.0),
        ([70], 2.0),
        ([80], 3.0),
        ([90], 4.0),
    ],
)
def test_gpa(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], None, [-1], [101]])
def test_gpa_rejects_empty_or_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.79, 15, False, 70),
        (3.4, 12, False, 70),
        (3.39, 12, False, 50),
        (3.0, 0, False, 50),
        (2.99, 60, False, 0),
        (3.8, 14, False, 70),
        (3.4, 11, False, 50),
        (3.8, 15, True, 0),
        (0.0, 0, False, 0),
    ],
)
def test_scholarship_boundaries(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [
        (-0.01, 0),
        (4.01, 0),
        (float("inf"), 0),
        (2.0, -1),
    ],
)
def test_scholarship_rejects_invalid_values(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 10, 10, 30, 60),
        (5, 20, 5, 5, 15, 50),
    ],
)
def test_total_score_boundaries(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == expected


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 51, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_rejects_invalid_components(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.xfail(
    strict=True,
    reason="Confirmed bug: lab=41 is accepted even though lab scores are limited to 0-40",
)
def test_lab_41_is_rejected():
    with pytest.raises(ValueError):
        calc.total_score(10, 41, 10, 10, 30)


@pytest.mark.xfail(
    strict=True,
    reason="Confirmed bug: lab=50 exceeds the specified 0-40 lab limit and violates the 0-100 total invariant",
)
def test_total_score_invariant_for_invalid_lab_score():
    try:
        total = calc.total_score(10, 50, 10, 10, 30)
    except ValueError:
        return

    assert 0 <= total <= 100
