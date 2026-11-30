class Student:
    def __init__(self, first_name, last_name):
        self.first_name = first_name
        self.last_name = last_name
        self.grades = []  # لیست تاپل‌های (نمره، واحد)

    def add_grade(self, score, units):
        self.grades.append((score, units))

    def average(self):
        total_units = sum(u for _, u in self.grades)
        if total_units == 0:
            return 0.0
        weighted_sum = sum(s * u for s, u in self.grades)
        return weighted_sum / total_units

    def is_probation(self):
        """مشروط: معدل کمتر از ۱۲"""
        return self.average() < 12

    def __str__(self):
        return f"{self.first_name} {self.last_name} - معدل: {self.average():.2f}"


class StudentManager:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def sort_by_last_name(self):
        return sorted(self.students, key=lambda s: s.last_name)

    def max_average(self):
        return max(self.students, key=lambda s: s.average())

    def min_average(self):
        return min(self.students, key=lambda s: s.average())

    def probation_list(self):
        return [s for s in self.students if s.is_probation()]


def main():
    manager = StudentManager()

    # داده نمونه
    s1 = Student("علی", "رضایی")
    s1.add_grade(18, 3)
    s1.add_grade(15, 2)
    s1.add_grade(17, 3)

    s2 = Student("محمد", "احمدی")
    s2.add_grade(10, 3)
    s2.add_grade(8, 2)

    s3 = Student("زهرا", "کریمی")
    s3.add_grade(20, 4)
    s3.add_grade(19, 3)

    manager.add_student(s1)
    manager.add_student(s2)
    manager.add_student(s3)

    while True:
        print("\n=== منوی اصلی ===")
        print("1. چاپ دانشجوها بر اساس فامیل")
        print("2. بیشترین معدل")
        print("3. کمترین معدل")
        print("4. لیست دانشجوهای مشروط")
        print("5. نمایش معدل همه دانشجوها")
        print("0. خروج")
        choice = input("انتخاب: ")

        if choice == "1":
            for s in manager.sort_by_last_name():
                print(s)
        elif choice == "2":
            print("بیشترین معدل:", manager.max_average())
        elif choice == "3":
            print("کمترین معدل:", manager.min_average())
        elif choice == "4":
            probs = manager.probation_list()
            if probs:
                for p in probs:
                    print(p)
            else:
                print("هیچ دانشجوی مشروطی وجود ندارد.")
        elif choice == "5":
            for s in manager.students:
                print(s)
        elif choice == "0":
            break
        else:
            print("گزینه نامعتبر!")


if __name__ == "__main__":
    main()