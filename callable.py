class Function:
    def __init__(self, function):
        self.function = function
    def call(self, argument):
        return self.function(argument)

