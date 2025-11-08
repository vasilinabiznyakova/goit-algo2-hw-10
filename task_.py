from typing import Set, List, Optional


# Визначення класу Teacher
class Teacher:
    def __init__(
        self,
        first_name: str,
        last_name: str,
        age: int,
        email: str,
        can_teach_subjects: Set[str],
    ):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = set(can_teach_subjects)
        self.assigned_subjects: Set[str] = set()


def create_schedule(
    subjects: Set[str], teachers: List[Teacher]
) -> Optional[List[Teacher]]:
    uncovered = set(subjects)
    remaining = teachers[:]
    schedule: List[Teacher] = []

    while uncovered and remaining:
        best_teacher = None
        best_new_cover: Set[str] = set()

        for t in remaining:
            newly = t.can_teach_subjects & uncovered
            if (
                (len(newly) > len(best_new_cover))
                or (
                    len(newly) == len(best_new_cover)
                    and best_teacher is not None
                    and t.age < best_teacher.age
                )
                or (len(newly) == len(best_new_cover) and best_teacher is None)
            ):
                best_teacher = t
                best_new_cover = newly

        if best_teacher is None or len(best_new_cover) == 0:
            return None  # неможливо покрити всі предмети

        best_teacher.assigned_subjects = set(best_new_cover)
        schedule.append(best_teacher)
        uncovered -= best_new_cover
        remaining.remove(best_teacher)

    if uncovered:
        return None

    return schedule


if __name__ == "__main__":
    # Множина предметів
    subjects = {"Математика", "Фізика", "Хімія", "Інформатика", "Біологія"}

    # Створення списку викладачів
    teachers = [
        Teacher(
            "Олександр",
            "Іваненко",
            45,
            "o.ivanenko@example.com",
            {"Математика", "Фізика"},
        ),
        Teacher("Марія", "Петренко", 38, "m.petrenko@example.com", {"Хімія"}),
        Teacher(
            "Сергій",
            "Коваленко",
            50,
            "s.kovalenko@example.com",
            {"Інформатика", "Математика"},
        ),
        Teacher(
            "Наталія", "Шевченко", 29, "n.shevchenko@example.com", {"Біологія", "Хімія"}
        ),
        Teacher(
            "Дмитро",
            "Бондаренко",
            35,
            "d.bondarenko@example.com",
            {"Фізика", "Інформатика"},
        ),
        Teacher("Олена", "Гриценко", 42, "o.grytsenko@example.com", {"Біологія"}),
    ]

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(
                f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}"
            )
            print(
                f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n"
            )
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
