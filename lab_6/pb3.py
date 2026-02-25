"""
Design an object-oriented quiz system using inheritance.
The system should be able to handle different types of questions (single-choice, multiple-choice, and open-ended),
evaluate user answers, and compute a total score.

Requirements:
    - Base class: Question
        Attributes:
            text: the question text
            points: the number of points this question is worth
        Methods:
            check(answer): verifies whether the given answer is correct. This method should be overridden in subclasses.
            __str__(): returns a formatted string with the question text.


    - Subclass: SingleChoiceQuestion
        Attributes:
            Inherits text and points from Question
            options: list of possible answers
            correct_answer: the correct option (string)
        Method:
            check(answer): returns True if answer == correct_answer, otherwise False.

    - Subclass: MultipleChoiceQuestion
        Attributes:
            options: list of possible answers
            correct_answers: list of correct options (e.g., ["A", "C"])
        Method:
            check(answer): the answer parameter is expected to be a list; returns True only if all answers match (order does not matter).

    - Subclass: OpenQuestion
        Attributes:
            correct_answer: expected string answer
        Method:
            check(answer): case-insensitive comparison between the given answer and the correct one.

    - Class: Quiz
        Attributes:
            title: quiz title
            questions: a list of Question objects
        Methods:
            add_question(question): adds a question to the quiz
            evaluate(answers): receives a list of answers, one per question, and returns: total score obtained and total possible points
"""


class Question:
    def __init__(self, text, points):
        self.text = text
        self.points = points

    def check(self, answer):
        # metoda care va fi suprascrisa in subclase
        raise NotImplementedError("Subclasa trebuie sa implementeze metoda check()")

    def __str__(self):
        return f"{self.text} ({self.points} puncte)"


class SingleChoiceQuestion(Question):
    def __init__(self, text, points, options, correct_answer):
        super().__init__(text, points)
        self.options = options
        self.correct_answer = correct_answer

    def check(self, answer):
        return answer == self.correct_answer

    def __str__(self):
        opts = "\n".join([f" - {opt}" for opt in self.options])
        return f"{super().__str__()}\nOptiuni:\n{opts}"


class MultipleChoiceQuestion(Question):
    def __init__(self, text, points, options, correct_answers):
        super().__init__(text, points)
        self.options = options
        self.correct_answers = set(correct_answers)

    def check(self, answer):
        # compar seturile pentru a ignora ordinea
        return set(answer) == self.correct_answers

    def __str__(self):
        opts = "\n".join([f" [ ] {opt}" for opt in self.options])
        return f"{super().__str__()} (Alege mai multe)\nOptiuni:\n{opts}"


class OpenQuestion(Question):
    def __init__(self, text, points, correct_answer):
        super().__init__(text, points)
        self.correct_answer = correct_answer

    def check(self, answer):
        # comparare case-insensitive (ignora literele mari/mici)
        return str(answer).strip().lower() == self.correct_answer.lower()


class Quiz:
    def __init__(self, title):
        self.title = title
        self.questions = []

    def add_question(self, question):
        self.questions.append(question)

    def evaluate(self, user_answers):
        total_score = 0
        max_possible = 0

        for i, question in enumerate(self.questions):
            max_possible += question.points
            # verific daca raspunsul oferit este corect
            if question.check(user_answers[i]):
                total_score += question.points

        return total_score, max_possible

q1 = SingleChoiceQuestion("Care este capitala Frantei?", 5, ["Berlin", "Paris", "Londra"], "Paris")
q2 = MultipleChoiceQuestion("Care sunt limbaje de programare?", 10, ["Python", "HTML", "Java", "CSS"],
                            ["Python", "Java"])
q3 = OpenQuestion("Cine a scris poezia 'Luceafarul'?", 15, "Mihai Eminescu")

my_quiz = Quiz("Test de Cultura Generala")
my_quiz.add_question(q1)
my_quiz.add_question(q2)
my_quiz.add_question(q3)

answers = ["Paris", ["Java", "Python"], "mihai eminescu"]

score, total = my_quiz.evaluate(answers)

print(f"Quiz: {my_quiz.title}")
print(f"Scor obtinut: {score} din {total} puncte posibile.")