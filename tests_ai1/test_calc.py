import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [(0, "F"), (59.99, "F"), (60, "D"), (70, "C"), (80, "B"), (90, "A"), (100, "A")],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_out_of_range_scores(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_averages_grade_points():
    assert calc.gpa([90, 80, 70, 60, 0, 95]) == pytest.approx(14 / 6)


def test_gpa_rejects_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("gpa", "credits", "violation", "expected"),
    [(3.8, 15, False, 100), (3.8, 14, False, 70), (3.4, 12, False, 70),
     (3.4, 11, False, 50), (3.0, 0, False, 50), (2.99, 15, False, 0),
     (4.0, 15, True, 0)],
)
def test_scholarship_rules(gpa, credits, violation, expected):
    assert calc.scholarship(gpa, credits, violation) == expected


@pytest.mark.parametrize(("gpa", "credits"), [(-0.01, 0), (4.01, 0), (3.0, -1)])
def test_scholarship_rejects_invalid_inputs(gpa, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, False)


@pytest.mark.parametrize(
    ("components", "expected"),
    [((0, 0, 0, 0, 0), 0), ((10, 40, 10, 10, 30), 100), ((5, 20, 3, 4, 15), 47)],
)
def test_total_score_adds_valid_components(components, expected):
    assert calc.total_score(*components) == expected


@pytest.mark.xfail(strict=True, reason="Known bug: lab scores above 40 can be accepted")
def test_total_score_rejects_lab_41():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)


@pytest.mark.parametrize(
    "components",
    [
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_rejects_out_of_range_components(components):
    with pytest.raises(ValueError):
        calc.total_score(*components)
