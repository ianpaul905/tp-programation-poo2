class Student:
    def __init__(self, nom, notes):
        self.nom = nom
        self.notes = notes
    def average(self):
        if not self.notes:
            return 0
        return sum(self.notes) / len(self.notes)
s1 = Student("Alice", [85, 90, 78, 92, 88])
print(f"Moyenne d'{s1.nom}: {s1.average():.1f}")
