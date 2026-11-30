QUESTIONS = ["How satisfied are you with the course?",
             "How clear were the lessons?",
             "How useful were the exercises?"]


class SurveyResponse:
    def __init__(self, group, ratings):
        self.__group = group
        self.__ratings = ratings

    def get_group(self):
        return self.__group

    def get_ratings(self):
        return self.__ratings

    def set_response(self, group, ratings):
        self.__group = group
        self.__ratings = ratings

    def matches(self, minimums):
        for i in range(3):
            if self.__ratings[i] < minimums[i]:
                return False
        return True


class SurveyAnalyzer:
    def __init__(self):
        self.responses = {
            "1": SurveyResponse("A", [5, 4, 3]),
            "2": SurveyResponse("A", [3, 4, 5]),
            "3": SurveyResponse("B", [2, 3, 4])
        }

    def by_group(self, group):
        found = []
        for response in self.responses.values():
            if response.get_group().lower() == group.lower():
                found.append(response)
        return found


def read_ratings():
    ratings = []
    for question in QUESTIONS:
        print(question)
        rating = input("Enter a number from 1 to 5: ").strip()
        while rating not in ["1", "2", "3", "4", "5"]:
            rating = input("Invalid rating. Enter 1 to 5: ").strip()
        ratings.append(int(rating))
    return ratings


def question_ratings(responses, question):
    ratings = []
    for response in responses:
        ratings.append(response.get_ratings()[question])
    return ratings


def show_stats(responses):
    if len(responses) == 0:
        print("No responses.")
        return

    for i in range(3):
        ratings = question_ratings(responses, i)
        print(QUESTIONS[i])
        print("Average:", round(sum(ratings) / len(ratings), 2))
        for rating in range(1, 6):
            print("Rating", rating, "count:", ratings.count(rating))


def compare(analyzer):
    first = input("First group: ").strip()
    second = input("Second group: ").strip()
    group1 = analyzer.by_group(first)
    group2 = analyzer.by_group(second)
    if not group1 or not group2:
        print("One or both groups have no responses.")
        return
    for i in range(3):
        avg1 = sum(question_ratings(group1, i)) / len(group1)
        avg2 = sum(question_ratings(group2, i)) / len(group2)
        print(QUESTIONS[i])
        print(first, "average:", round(avg1, 2))
        print(second, "average:", round(avg2, 2))
        print("First minus second:", round(avg1 - avg2, 2))


def change(responses, choice):
    response_id = input("Response ID: ").strip()
    if not response_id:
        print("Enter a nonempty ID.")
    elif choice == "1" and response_id in responses:
        print("That ID already exists.")
    elif choice != "1" and response_id not in responses:
        print("ID not found.")
    elif choice == "3":
        del responses[response_id]
        print("Response removed.")
    else:
        group = input("Group name: ").strip()
        if group:
            ratings = read_ratings()
            if choice == "1":
                responses[response_id] = SurveyResponse(group, ratings)
            else:
                responses[response_id].set_response(group, ratings)
            print("Response recorded.")
        else:
            print("Enter a group name.")


def show_matches(responses):
    print("Enter the minimum rating for each question.")
    minimums = read_ratings()
    matches = []
    for response_id, response in responses.items():
        if response.matches(minimums):
            print(response_id, response.get_group(), response.get_ratings())
            matches.append(response)
    print("Matching responses:", len(matches))
    if len(matches) > 0:
        for i in range(3):
            ratings = question_ratings(matches, i)
            print(QUESTIONS[i])
            print("Average:", round(sum(ratings) / len(ratings), 2))


analyzer = SurveyAnalyzer()
while True:
    print()
    print("1. Add")
    print("2. Edit")
    print("3. Remove")
    print("4. Statistics")
    print("5. Compare groups")
    print("6. Filter")
    print("0. Exit")
    choice = input("Choice: ").strip()

    if choice == "0":
        break
    elif choice in ["1", "2", "3"]:
        change(analyzer.responses, choice)
    elif choice == "4":
        show_stats(analyzer.responses.values())
    elif choice == "5":
        compare(analyzer)
    elif choice == "6":
        show_matches(analyzer.responses)
    else:
        print("Invalid choice.")
