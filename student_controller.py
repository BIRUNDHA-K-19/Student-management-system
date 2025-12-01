from student_model import Student
from file_manager import FileManager

class StudentController:
    """Controller handling student operations."""

    def __init__(self) -> None:
        self.store: FileManager = FileManager()
        raw: dict = self.store.load()

        # Convert raw dict into Student objects
        self.data: dict[str, Student] = {
            r: Student(v["name"], r, v["dept"], v["cgpa"])
            for r, v in raw.items()
        }

    def add_student(self, name: str, roll: str, dept: str, cgpa: float) -> str:
        """Add a new student."""
        if roll in self.data:
            return "Roll already exists"
        self.data[roll] = Student(name, roll, dept, cgpa)
        self.store.save({r: s.to_dict() for r, s in self.data.items()})
        return "Student added"

    def search_student(self, roll: str) -> str:
        """Search for a student by roll number."""
        return self.data[roll].to_string() if roll in self.data else "Not found"

    def update_student(self, roll: str, name: str, dept: str, cgpa: float) -> str:
        """Update student details."""
        if roll not in self.data:
            return "Roll not found"
        self.data[roll] = Student(name, roll, dept, cgpa)
        self.store.save({r: s.to_dict() for r, s in self.data.items()})
        return "Updated"

    def delete_student(self, roll: str) -> str:
        """Delete a student by roll number."""
        if roll not in self.data:
            return "Roll not found"
        del self.data[roll]
        self.store.save({r: s.to_dict() for r, s in self.data.items()})
        return "Deleted"

    def view_all(self) -> str:
        """View details of all students."""
        return "\n".join(s.to_string() for s in self.data.values()) or "No records"
