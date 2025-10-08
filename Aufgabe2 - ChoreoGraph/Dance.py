class Dance:
    def __init__(self, name, length, pattern, INITIAL_STATE):
        self.name = name
        self.length = int(length)
        self.pattern = pattern
        self.INITIAL_STATE = INITIAL_STATE
        self.__pattern_transformation(INITIAL_STATE)

    def set_maxMultiplier(self, maxMultiplier):
        self.maxMultiplier = maxMultiplier

    def __pattern_transformation(self, INITIAL_STATE):
        self.transformation = []
        for letter in self.pattern:
            index = INITIAL_STATE.find(letter)
            self.transformation.append(index)

    def exec_pattern(self, currentState):
        newState = ""
        for index in self.transformation:
            newState += currentState[index]
        return newState
