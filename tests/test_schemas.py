from dataclasses import FrozenInstanceError

import pytest

from schemas import Request, Summation, Users, get_user, greet, summ


def test_greet():
    assert greet("Hello") == "Your name is : Hello and age:25"


def test_get_user_not_zero():
    assert get_user(2) == "Helloo!"


def test_get_user_zero():
    assert get_user(0) is None


def test_summ():
    assert summ([1, 2, 3]) == 1


def test_user_details_initial():
    u = Users("Ash", 30, 1000.0)
    assert u.name == "Ash"
    assert u.age == 30
    assert u.salary == 1000.00


def test_user_details_name_change():
    u = Users("Ash", 30, 1000.0)
    u.name = "Bash"
    assert u.name == "Bash"


def test_user_frozen():
    r = Request("checking")
    with pytest.raises(FrozenInstanceError):
        r.__setattr__("prompt", "bye")


def test_two_request_hashable():
    r1 = Request("wow")
    r2 = Request("wow")
    assert len({r1, r2}) == 1


def test_summation_lists_are_not_shared():
    a = Summation()
    b = Summation()
    a.values.append(1)
    assert a.values == [1]
    assert b.values == []
