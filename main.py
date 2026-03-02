from dataclasses import dataclass, field
from typing import Dict, List, Set


@dataclass
class Student:
    student_id: str
    name: str


@dataclass
class Course:
    course_id: str
    title: str
    capacity: int
    enrolled_students: Set[str] = field(default_factory=set)


class EnrollmentSystem:
    def __init__(self) -> None:
        self.students: Dict[str, Student] = {}
        self.courses: Dict[str, Course] = {}

    def add_student(self, student_id: str, name: str) -> None:
        if student_id in self.students:
            raise ValueError(f"Student ID '{student_id}' already exists.")
        self.students[student_id] = Student(student_id=student_id, name=name)

    def add_course(self, course_id: str, title: str, capacity: int) -> None:
        if course_id in self.courses:
            raise ValueError(f"Course ID '{course_id}' already exists.")
        if capacity <= 0:
            raise ValueError("Course capacity must be greater than 0.")
        self.courses[course_id] = Course(course_id=course_id, title=title, capacity=capacity)

    def enroll_student(self, student_id: str, course_id: str) -> None:
        if student_id not in self.students:
            raise ValueError(f"Student ID '{student_id}' not found.")
        if course_id not in self.courses:
            raise ValueError(f"Course ID '{course_id}' not found.")

        course = self.courses[course_id]
        if student_id in course.enrolled_students:
            raise ValueError(f"Student '{student_id}' is already enrolled in '{course_id}'.")
        if len(course.enrolled_students) >= course.capacity:
            raise ValueError(f"Course '{course_id}' is full.")

        course.enrolled_students.add(student_id)

    def get_student_courses(self, student_id: str) -> List[Course]:
        if student_id not in self.students:
            raise ValueError(f"Student ID '{student_id}' not found.")
        return [course for course in self.courses.values() if student_id in course.enrolled_students]

    def list_enrollments(self) -> str:
        lines = []
        for course in self.courses.values():
            enrolled_names = [self.students[sid].name for sid in sorted(course.enrolled_students)]
            lines.append(
                f"{course.course_id} - {course.title} ({len(course.enrolled_students)}/{course.capacity}): "
                f"{', '.join(enrolled_names) if enrolled_names else 'No students enrolled'}"
            )
        return "\n".join(lines) if lines else "No courses available."


def demo() -> None:
    system = EnrollmentSystem()

    system.add_student("S001", "Alice")
    system.add_student("S002", "Bob")

    system.add_course("C101", "Mathematics", 2)
    system.add_course("C102", "Physics", 1)

    system.enroll_student("S001", "C101")
    system.enroll_student("S002", "C101")
    system.enroll_student("S001", "C102")

    print("Enrollment Summary")
    print("------------------")
    print(system.list_enrollments())

    print("\nCourses for Alice:")
    for course in system.get_student_courses("S001"):
        print(f"- {course.course_id}: {course.title}")


if __name__ == "__main__":
    demo()
