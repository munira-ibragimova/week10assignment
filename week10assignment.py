class InterviewError(Exception):
    pass

class ApplicantAlreadyRegisteredError(InterviewError):
    def __init__(self, name):
        self.name = name
        super().__init__(f"applicant already registered: {name}")

class ApplicantNotRegisteredError(InterviewError):
    def __init__(self, name):
        self.name = name
        super().__init__(f"applicant not registered: {name}")

class InvalidCategoryError(InterviewError):
    def __init__(self, category, valid_categories):
        self.category = category
        self.valid_categories = valid_categories
        super().__init__(f"invalid category {category}. valid categories: {valid_categories}")

class InterviewScorer:
    def __init__(self, max_scores):
        self.max_scores = max_scores
        self.submissions = {}

    def register_applicant(self, name):
        if name in self.submissions:
            raise ApplicantAlreadyRegisteredError(name)
        self.submissions[name] = {}

    def record_score(self, name, category, score):
        try:
            applicant_record = self.submissions[name]
        except KeyError:
            raise ApplicantNotRegisteredError(name) from None

        if category not in self.max_scores:
            raise InvalidCategoryError(category, list(self.max_scores.keys()))

        applicant_record[category] = score

    def evaluate(self, name):
        try:
            applicant_scores = self.submissions[name]
        except KeyError:
            raise ApplicantNotRegisteredError(name) from None

        if not applicant_scores:
            return 0

        total_score = 0
        for category, score in applicant_scores.items():
            total_score += score

        max_total = sum(self.max_scores.values())
        percent = (total_score / max_total) * 100
        return int(percent)


categories = {
    "python": 20,
    "sql": 15,
    "communication": 10,
    "problem_solving": 25
}

scorer = InterviewScorer(categories)

scorer.register_applicant("Nodira")
scorer.register_applicant("Rustam")

scorer.record_score("Nodira", "python", 18)
scorer.record_score("Nodira", "sql", 12)
scorer.record_score("Nodira", "communication", 9)
scorer.record_score("Nodira", "problem_solving", 20)

scorer.record_score("Rustam", "python", 10)
scorer.record_score("Rustam", "sql", 5)

print(f"Nodira: {scorer.evaluate('Nodira')}%")
print(f"Rustam: {scorer.evaluate('Rustam')}%")

tests = [
    lambda: scorer.register_applicant("Nodira"),
    lambda: scorer.record_score("Temur", "python", 15),
    lambda: scorer.record_score("Rustam", "java", 10),
]

for test in tests:
    try:
        test()
    except InterviewError as e:
        print(e)
