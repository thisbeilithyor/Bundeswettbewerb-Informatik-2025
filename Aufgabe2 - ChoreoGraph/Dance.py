class Dance:
    def __init__(self, name, length, pattern, INITIAL_STATE):
        self.name = name
        self.length = int(length)
        self.pattern = pattern
        self.INITIAL_STATE = INITIAL_STATE
        self.__pattern_transformation(INITIAL_STATE)
        self.movement_distance = self.__calculate_movement_distance(INITIAL_STATE, self.pattern)

    def set_maxMultiplier(self, maxMultiplier):
        self.maxMultiplier = maxMultiplier

    def __pattern_transformation(self, INITIAL_STATE):
        self.transformation = []
        for letter in self.pattern:
            index = INITIAL_STATE.find(letter)
            self.transformation.append(index)
    
    def __calculate_movement_distance(self, INITIAL_STATE, pattern):
        sum = 0
        for letter in INITIAL_STATE:
            initial_index = INITIAL_STATE.find(letter)
            pattern_index = pattern.find(letter)
            movement_distance = initial_index - pattern_index
            if movement_distance < 0:
                movement_distance = movement_distance * -1
            sum += movement_distance
        return sum

    def exec_pattern(self, currentState):
        newState = ""
        for index in self.transformation:
            newState += currentState[index]
        return newState
