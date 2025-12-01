class Student:
    """Model class representing a student."""

    def to_dict(self) -> dict[str, str | float]:
        """Convert object to dictionary."""
        return {
            "roll": self.roll,       # added roll for completeness
            "name": self._name,
            "dept": self.dept,
            "cgpa": self.cgpa
        }

    def to_dict(self) -> dict[str, str | float]:
        """Convert object to dictionary."""
        return {
            "name": self.name,
            "dept": self.dept,
            "cgpa": self.cgpa
        }

    def to_string(self) -> str:
        """Readable string of student details."""
        return f"{self.roll} - {self.name} ({self.dept}) | CGPA: {self.cgpa}"
