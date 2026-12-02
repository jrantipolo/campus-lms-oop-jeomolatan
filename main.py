from abc import ABC, abstractmethod

class AcademicTask(ABC):
    def __init__(self, title:str, max_point:int):
        self.title = title
        self.max_points = max_point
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

    def accept_submission(self, student_name):
        if self.__is_locked == True:
            print(ValueError("Error: Deadline has passed. Submission rejected"))
        elif self.__is_locked == False:
            print(f"Submission accepted for {student_name}")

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

class Essay(AcademicTask):
    def __init__(self, title, max_points, minimum_words):
        super().__init__(title, max_points)
        self.__minimum_words = minimum_words
        self.submitted_word_count = 0

    def submit_work(self, word_count):
        self.submitted_word_count = word_count
        print(f"Essay submitted: {self.title}")

    def grade_work(self):
        self.is_graded = True
        if self.submitted_word_count >= self.__minimum_words:
            return float(self.max_points)
        else:
            return float(self.max_points - (self.max_points * 0.20))

    def get_details(self):
        print(f"[ESSAY] {self.title} - Max Points: {self.max_points} | Minimum Words: {self.__minimum_words}")

class BatchGrader:
    def process_grades(self, assignment_list: list, student_profile):
        print(f"--- Running Auto-Grader for {student_profile.student_name} ---")

        for assignment in assignment_list:
            assignment.get_details()
            score = assignment.grade_work()
            student_profile.add_points(score)

        print(f"\nFinal Grade Processed! Total Score: {student_profile.get_current_score()}")

class Quiz(AcademicTask):
    def __init__(self, title, max_points, total_questions):
        super().__init__(title, max_points)
        self.__total_questions = total_questions
        self.correct_answers = 0

    def submit_work(self, correct_answers):
        self.correct_answers = correct_answers
        print(f"Quiz submitted: {self.title}")

    def grade_work(self):  
        self.is_graded = True
        return float(self.max_points * self.correct_answers / self.__total_questions)

    def get_details(self):
        print(f"[QUIZ] {self.title} - Max Points: {self.max_points}")

jayn = StudentProfile("Jayn", "S12345")
course = CoursePortal("Biology 101")

course.accept_submission(jayn.student_name)

quiz1 = Quiz("Quiz 1", 10, 5)      
quiz1.submit_work(5)

quiz2 = Quiz("Quiz 2", 10, 5)
quiz2.submit_work(4)           

essay1 = Essay("Essay 1", 20, 300)
essay1.submit_work(350)

essay2 = Essay("Essay 2", 20, 300)
essay2.submit_work(200)

mixed_list = [quiz1, quiz2, essay1, essay2]

grader = BatchGrader()
grader.process_grades(mixed_list, jayn)