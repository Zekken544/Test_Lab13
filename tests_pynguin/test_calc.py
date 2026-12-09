#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_0 = calc_.gpa(scores={False, True, False})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    var_0 = calc_.gpa(scores={False, True, False})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_2 = calc_.scholarship(
        gpa_val=var_0, credits=var_0, has_violation=b"\x9f\x95f\x10\xbc\x18\xdc"
    )
    assert var_2 == 0


def test_2():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"](#\xf6\x90\x83\xe6~\x94\xa8")


def test_3():
    var_0 = True
    var_31 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_31 == 5
    var_35 = float
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=var_31, credits=var_35, has_violation=[False, -5686.8]
        )


def test_4():
    var_0 = calc_.gpa(scores={False, True, False})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_2 = calc_.scholarship(
        gpa_val=var_0, credits=var_0, has_violation=b"\x9f\x95f\x10\xbc\x18\xdc"
    )
    assert var_2 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_2)


def test_5():
    var_0 = calc_.gpa(scores={False, True, False})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_11 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_11 == 0
    var_12 = calc_.scholarship(gpa_val=3.8, credits=var_11, has_violation=var_11)
    assert var_12 == 50
    var_17 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-2891, credits=var_17, has_violation=var_0)


def test_6():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=3.04, lab=2296, quiz1={-169, -1751}, quiz2=set(), exam=3248.31
        )


def test_7():
    var_0 = True
    var_31 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0
    )
    assert var_31 == 5


def test_8():
    var_0 = calc_.gpa(scores={False, True, False})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_2 = calc_.scholarship(
        gpa_val=var_0, credits=var_0, has_violation=b"\x9f\x95f\x10\xbc\x18\xdc"
    )
    assert var_2 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores={-1973, "Hy", -1616.47})


def test_9():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-2996,
            lab={"TT|", "u#Z1\\`emh?;", -1047.6},
            quiz1="q*%.K2?|f2",
            quiz2=set(),
            exam=list,
        )


def test_10():
    var_0 = calc_.gpa(scores={False, True, False})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=525, lab=var_0, quiz1=var_0, quiz2={}, exam=var_0)


def test_11():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x1d6?\xf99@e")


def test_12():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"Q\x940\xc0\xbe\x1cL\x89>\xb49\xfb\xc1C\xd8\x85\x80g\xea")


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"K~\xf4\xd66\xd1U\x1e \x81")


def test_14():
    var_0 = calc_.gpa(scores={False, True, False})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_2 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_2 == 0


def test_15():
    var_0 = calc_.gpa(scores={False, True, False})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_2 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_2 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_2, quiz1=1827, quiz2=int, exam=var_2)


def test_16():
    var_11 = str
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=-2201.77, quiz1=var_11, quiz2=[], exam=var_11)


def test_17():
    var_0 = calc_.gpa(scores={False, True, False})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_0, credits=-3210, has_violation=var_0)


def test_18():
    var_0 = True
    var_85 = calc_.scholarship(gpa_val=3.8, credits=var_0, has_violation=set())
    assert var_85 == 50


def test_19():
    var_0 = True
    var_68 = calc_.total_score
    var_69 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_68)
    assert var_69 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_69, lab=var_0, quiz1=var_0, quiz2=-3332.08, exam=[])


def test_20():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=-1339, quiz2=object, exam=1)


def test_21():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=-1216.63)


def test_22():
    var_0 = True
    with pytest.raises(ValueError):
        calc_.total_score(att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=1927)


def test_23():
    var_0 = calc_.gpa(scores={False, True, False})
    assert var_0 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_11 = calc_.scholarship(gpa_val=var_0, credits=var_0, has_violation=var_0)
    assert var_11 == 0
    var_12 = calc_.scholarship(gpa_val=3.8, credits=var_11, has_violation=var_11)
    assert var_12 == 50
    var_19 = calc_.total_score(
        att=var_0, lab=var_11, quiz1=1, quiz2=var_11, exam=var_11
    )
    assert var_19 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_25 = abs
    with pytest.raises(ValueError):
        calc_.total_score(att=1, lab=var_11, quiz1=var_11, quiz2=var_12, exam=var_25)


def test_24():
    var_0 = 159
    var_90 = calc_.scholarship(gpa_val=3.8, credits=var_0, has_violation=set())
    assert var_90 == 100
    with pytest.raises(ValueError):
        calc_.letter_grade(score=var_0)
