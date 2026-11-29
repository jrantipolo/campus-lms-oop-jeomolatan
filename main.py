from abc import ABC, abstractmethod

class AcademicTask(ABC):
    def __init__(self, title:str, max_point:int):
        self.title = title
        self.max_point = max_point
        self.is_graded = False

    @abstractmethod
    def submit_work(self):
        pass

    @abstractmethod
    def grade_work(self):
        pass

    @abstractmethod
    def get_details(self):
        pass

class CoursePortal:

    def __init__(self, student_name):
        self.student_name = student_name
        self.__is_locked = False

    def lock_portal(self):
        self.__is_locked = True
        print("Deadline passed. Portal locked.")

    def accept_submission(self):
        if self.__is_locked:
            raise ValueError("Error: Deadline has passed. Submission rejected.")
        print(f"Submission accepted for {self.student_name}.")


class StudentProfile:
    def __init__(self, student_name, student_id):
        self.student_name = student_name
        self.student_id = student_id
        self.__total_score = 0

    def add_points(self, points_earned):
        if points_earned < 0:
            raise ValueError("Cannot add negative points")
        self.__total_score += points_earned

    def get_current_score(self):
        return self.__total_score

jayn = StudentProfile("Jayn", "S12345")
curse = CoursePortal("Jayn")
curse.lock_portal()
#curse.accept_submission() 
jayn.add_points(-10)
print(jayn.get_current_score())