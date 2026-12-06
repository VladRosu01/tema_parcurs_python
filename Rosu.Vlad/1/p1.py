import math


class Employee:
    """Clasa de baza pentru toti angajatii."""
    emp_count = 0  # variabila de clasa: numarul total de angajati creati

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}  # dictionar task_name: status
        Employee.emp_count += 1

    def display_employee(self):
        print(f"Employee Name: {self.name}, Salary: {self.salary}")

    def modify_task(self, task_name, status="New"):
        self.tasks[task_name] = status


class Manager(Employee):
    """Manager = Employee + task-uri, pozitie si departament."""
    mgr_count = 0  # variabila de clasa: numarul de manageri creati

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.tasks = dict(task)   # task = dictionar {nume_task: status}
        self.position = position
        # departament = nr. echipei + numele de familie ale celor din echipa, separate prin '_'
        self.department = f"{TEAM}_{department}"
        Manager.mgr_count += 1

    def display_employee(self):
        # X % 6 == 4  ->  se afiseaza doar pozitia
        print(f"Manager Position: {self.position}")


# ---- Date student: Rosu Vlad Bogdan ----
X = len("VladBogdan")  # 10 -> toate prenumele (Vlad + Bogdan = 4 + 6)
Y = len("Rosu")        # 4  -> numele de familie
TEAM = "E21_Rosu_Bobos"  # cod echipa + numele de familie din echipa


def rezolvare_problema_1():
    print(f"X = {X}, Y = {Y}, X % 6 = {X % 6}")

    emp1 = Employee("Andrei", 4000)
    emp2 = Employee("Maria", 4500)

    # Y/5 = 0.8 si Y/6 = 0.67 -> rotunjite in sus (ceil), altfel nu s-ar crea nimic
    nr_manageri = math.ceil(Y / 5)   # 1
    nr_taskuri = math.ceil(Y / 6)    # 1

    manageri = []
    for i in range(1, nr_manageri + 1):
        taskuri = {f"T{j}": "New" for j in range(1, nr_taskuri + 1)}
        manageri.append(Manager(
            name="Vlad Rosu",
            salary=8000,
            task=taskuri,
            position="Team Lead",
            department="Dezvoltare",
        ))

    print("\nAngajati:")
    emp1.display_employee()
    emp2.display_employee()

    print("\nManageri:")
    for m in manageri:
        m.display_employee()

    print("\nemp_count prin instanta Employee (emp1):", emp1.emp_count)
    print("emp_count prin instanta Manager (manageri[0]):", manageri[0].emp_count)
    print("mgr_count (clasa Manager):", Manager.mgr_count)


if __name__ == "__main__":
    rezolvare_problema_1()
