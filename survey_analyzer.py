from survey_response import SurveyResponse

class SurveyAnalyzer:
    def __init__(self):
        self.responses = {}
        self.load_responses()

    def load_responses(self):
        try:
            with open("responses.txt", "r") as file:
                for line in file:
                    fields = line.strip().split(",")
                    response_id = fields[0]
                    group = fields[1]
                    ratings = [int(fields[2]), int(fields[3]), int(fields[4])]
                    self.responses[response_id] = SurveyResponse(group, ratings)
        except FileNotFoundError:
            self.responses = {
                "1": SurveyResponse("A", [5, 4, 3]),
                "2": SurveyResponse("A", [3, 4, 5]),
                "3": SurveyResponse("B", [2, 3, 4])
            }
            self.save_responses()

    def save_responses(self):
        with open("responses.txt", "w") as file:
            for response_id, response in self.responses.items():
                ratings = response.get_ratings()
                line = response_id + "," + response.get_group()
                for rating in ratings:
                    line = line + "," + str(rating)
                file.write(line + "\n")

    def by_group(self, group):
        found = []
        for response in self.responses.values():
            if response.get_group().lower() == group.lower():
                found.append(response)
        return found
