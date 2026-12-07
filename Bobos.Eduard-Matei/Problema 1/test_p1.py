import math

import pytest

import p1
from employee import Employee
from p1 import Manager, make_department


def make():
    return Manager("Ana", 7000, {"t1": "New", "t2": "Done"}, "QA",
                   make_department("E21", ["Bobos", "Rosu"]))


def test_x_y():
    assert p1.X == 12 and p1.Y == 5
    assert p1.X % 6 == 0


def test_number_of_objects():
    assert math.ceil(p1.Y / 5) == 1
    assert math.ceil(p1.Y / 6) == 1


def test_make_department():
    assert make_department("E21", ["Bobos", "Rosu"]) == "E21_Bobos_Rosu"


def test_inheritance_and_counters():
    mgr0, emp0 = Manager.mgr_count, Employee.empCount
    m = make()
    assert isinstance(m, Employee)
    assert Manager.mgr_count == mgr0 + 1
    assert Employee.empCount == emp0 + 1   # un manager e si angajat
    del m
    assert Manager.mgr_count == mgr0
    assert Employee.empCount == emp0


def test_tasks_loaded():
    assert make().tasks == {"t1": "New", "t2": "Done"}


@pytest.mark.parametrize("x, expected", [
    (0, "Salary: 7000"),
    (1, "Name: Ana"),
    (2, "Department: E21_Bobos_Rosu"),
    (3, "Task keys: ['t1', 't2']"),
    (4, "Position: QA"),
    (5, "Task values: ['New', 'Done']"),
])
def test_display_employee(monkeypatch, capsys, x, expected):
    monkeypatch.setattr(p1, "X", x)
    make().display_employee()
    assert capsys.readouterr().out.strip() == expected


def test_employee_display_full(capsys):
    Employee("Ion", 100).display_employee()
    out = capsys.readouterr().out
    assert "Ion" in out and "100" in out
