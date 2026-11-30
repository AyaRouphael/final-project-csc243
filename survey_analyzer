from survey_response import SurveyResponse
class SurveyAnalyzer:
    def __init__(self):
        self.responses = {"1": SurveyResponse("A", [5, 4, 3]),"2": SurveyResponse("A", [3, 4, 5]), "3": SurveyResponse("B", [2, 3, 4] }
    def by_group(self, group):
        found = []
        for response in self.responses.values():
            if response.get_group().lower() == group.lower():
                found.append(response)
        return found
