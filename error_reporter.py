from tokens import Token, TokenType

class RuntimeException(Exception):
    def __init__(self, token: Token, message):
        super().__init__()
        self.message = message
        self.token = token
class ErrorReporter:

    def __init__(self):
        self.had_error = False

    def error(self, token: Token, message):
        self.had_error = True
        if token.token_type == TokenType.EOF:
            self.print_error(token.line, ' at EOF ', message)
        else:
            if token.lexeme == '\n':
                token.lexeme = "new line"
            self.print_error(token.line, ' at ' + token.lexeme, message)
    def print_error(self, line, where, message):
        print(f"[line {line}] Error{where}: {message}")

    def runtime_error(self, e: RuntimeException):
        self.had_runtime_error = True
        print(f"Runtime exception, line: {e.token.line}, {e.token.lexeme}, {e.message}")

