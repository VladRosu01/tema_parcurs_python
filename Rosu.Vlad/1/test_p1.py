import math
import p1
from p1 import Employee, Manager


def make_manager():
    return Manager("Vlad", 8000, {"T1": "New"}, "Team Lead", "Dev")


def test_x_y_values():
    assert p1.X == 10 and p1.Y == 4 and p1.X % 6 == 4


def test_manager_is_employee():
    assert isinstance(make_manager(), Employee)


def test_counters():
    e0, m0 = Employee.emp_count, Manager.mgr_count
    make_manager()
    assert Manager.mgr_count == m0 + 1
    assert Employee.emp_count == e0 + 1  # un manager e si angajat


def test_department_prefix():
    assert make_manager().department == f"{p1.TEAM}_Dev"


def test_display_shows_only_position(capsys):
    make_manager().display_employee()
    out = capsys.readouterr().out
    assert "Team Lead" in out and "8000" not in out and "Vlad" not in out


def test_employee_display_full(capsys):
    Employee("Ana", 100).display_employee()
    out = capsys.readouterr().out
    assert "Ana" in out and "100" in out


def test_number_of_objects():
    assert math.ceil(p1.Y / 5) == 1 and math.ceil(p1.Y / 6) == 1
