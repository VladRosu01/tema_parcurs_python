import math
from employee import Employee  

#  student: Bobos Eduard-Matei, echipa E21
X = len("Eduard-Matei")           # 12 (se numara si cratima)
Y = len("Bobos")                  # 5 
TEAM = "E21"                      
SURNAMES = ["Bobos", "Rosu"]     

def make_department(team, surnames):
    return f"{team}_" + "_".join(surnames)


class Manager(Employee):
    mgr_count = 0  

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)   # seteaza name, salary, tasks, empCount
        self.tasks.update(task)          
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def display_employee(self):
        # Afisam campul cerut in functie de restul X % 6
        r = X % 6
        if r == 0:
            print("Salary:", self.salary)
        elif r == 1:
            print("Name:", self.name)
        elif r == 2:
            print("Department:", self.department)
        elif r == 3:
            print("Task keys:", list(self.tasks.keys()))
        elif r == 4:
            print("Position:", self.position)
        else:
            print("Task values:", list(self.tasks.values()))

    def __del__(self):
        Manager.mgr_count -= 1
        super().__del__()


def rezolvare_problema_1():
    print(f"X = {X}, Y = {Y}, X % 6 = {X % 6}")

    # Rotunjire in sus pentru Y/5 si Y/6
    nr_manageri = math.ceil(Y / 5)
    nr_taskuri = math.ceil(Y / 6)
    positions = ["Dev", "QA", "Support", "Team Lead", "Scrum Master"]
    department = make_department(TEAM, SURNAMES)

    managers = []
    for i in range(nr_manageri):
        tasks = {f"task_{i + 1}_{j + 1}": "New" for j in range(nr_taskuri)}
        managers.append(Manager(f"Manager{i + 1}", 8000 + 500 * i, tasks,
                                positions[i % len(positions)], department))

    employees = [Employee("Alin", "5000"), Employee("Maria", "5500")]

    print("--- Manageri ---")
    for m in managers:
        m.display_employee()
    print("--- Angajati ---")
    for e in employees:
        e.display_employee()

    print("--- Contoare ---")
    print("empCount via Employee:", employees[0].empCount)
    print("empCount via Manager:", managers[0].empCount)
    print("Manager.mgr_count:", Manager.mgr_count)


if __name__ == "__main__":
    rezolvare_problema_1()
