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
