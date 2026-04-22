class CustomContextManager:
    def __init__(self, filename):
        self.filename = filename
        self.file = None

    def __enter__(self):
        self.file = open(self.filename, 'w')
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()

class Logger:
    def __init__(self, filename):
        self.filename = filename

    def log(self, message):
        with CustomContextManager(self.filename) as file:
            file.write(message + '\n')

    def read_log(self):
        with open(self.filename, 'r') as file:
            return file.read()

class Calculator:
    def __init__(self, logger):
        self.logger = logger

    def add(self, a, b):
        result = a + b
        self.logger.log(f'Added {a} and {b}. Result = {result}')
        return result

    def subtract(self, a, b):
        result = a - b
        self.logger.log(f'Subtracted {b} from {a}. Result = {result}')
        return result

    def multiply(self, a, b):
        result = a * b
        self.logger.log(f'Multiplied {a} and {b}. Result = {result}')
        return result

    def divide(self, a, b):
        if b == 0:
            self.logger.log('Cannot divide by zero')
            return None
        result = a / b
        self.logger.log(f'Divided {a} by {b}. Result = {result}')
        return result

logger = Logger('log.txt')
calculator = Calculator(logger)

calculator.add(5, 3)
calculator.subtract(10, 4)
calculator.multiply(7, 2)
calculator.divide(9, 3)
calculator.divide(10, 0)

print(logger.read_log())