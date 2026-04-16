import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from model import recommend, search_products


def test_recommend_found():
    result = recommend("Mirror")
    assert isinstance(result, list)
    assert len(result) > 0


def test_recommend_not_found():
    result = recommend("xyzabc999")
    assert result == []


def test_recommend_case_insensitive():
    result1 = recommend("mirror")
    result2 = recommend("MIRROR")
    assert result1 == result2


def test_recommend_cached():
    result1 = recommend("Camera")
    result2 = recommend("Camera")
    assert result1 == result2


def test_search_found():
    result = search_products("Telephoto")
    assert len(result) >= 1


def test_search_not_found():
    result = search_products("xyzabc999")
    assert result == []
