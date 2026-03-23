from error_reporter import ErrorReporter
from tokens import Token, TokenType

keyword_dict = {
    "var": TokenType.VAR,
    "const": TokenType.CONST
}

class Scanner:
    def __init__(self, source: str, error_reporter: ErrorReporter):
        self.source = source
        self.tokens: list[Token] = []
        self.start = 0
        self.current = 0
        self.line = 1
        self.error_reporter = error_reporter

    def scan_tokens(self) -> list[Token]:
        while not self.is_at_end():
            self.start = self.current
            c = self.advance()
            self.scan_token(c)


        self.tokens.append(Token(TokenType.EOF, None, None, self.line))
        return self.tokens

    def scan_token(self, c: str):
        if c == '^':
            self.add_token_without_literal(TokenType.KARAT)
        elif c == '=':
            self.add_token_without_literal(TokenType.EQUAL)
        elif c == '(':
            self.add_token_without_literal(TokenType.LEFT_PAREN)
        elif c == ')':
            self.add_token_without_literal(TokenType.RIGHT_PAREN)
        elif c == '*':
            if self.match('='):
                self.add_token_without_literal(TokenType.STAR_EQUAL)
            else:
                self.add_token_without_literal(TokenType.STAR)
        elif c == '+':
            if self.match('='):
                self.add_token_without_literal(TokenType.PLUS_EQUAL)
            else:
                self.add_token_without_literal(TokenType.PLUS)
        elif c == '-':
            if self.match('='):
                self.add_token_without_literal(TokenType.MINUS_EQUAL)
            else:
                self.add_token_without_literal(TokenType.MINUS)
        elif c == '/':
            if self.match('='):
                self.add_token_without_literal(TokenType.SLASH_EQUAL)
            else:
                self.add_token_without_literal(TokenType.SLASH)
        elif c in [' ', '\t', '\r']:
            pass
        elif c == '\n':
            self.add_token_without_literal(TokenType.NEW_LINE)
            self.line += 1
        elif c == '#':
            while not self.is_at_end() and self.peek() != '\n':
                self.advance()
        else:
            if self.is_digit(c):
                self.number()
            elif c.isalpha():
                self.identifier()
            else:
                self.error_reporter.print_error(self.line, "", f"unexpected character '{c}'")

    def number(self):
        while self.is_digit(self.peek()) and not self.is_at_end():
            self.advance()

        if self.peek() == '.' and self.is_digit(self.peek_next()):
            self.advance()
            while self.is_digit(self.peek()):
                self.advance()

        value = float(self.source[self.start:self.current])
        self.add_token(TokenType.NUMBER, value)

    def identifier(self):
        while self.peek().isalnum():
            self.advance()

        text = self.source[self.start:self.current]
        token_type = keyword_dict.get(text)
        if token_type is None:
            token_type = TokenType.IDENTIFIER

        self.add_token_without_literal(token_type)

    def advance(self) -> str:
        c = self.source[self.current]
        self.current += 1
        return c

    def is_at_end(self):
        return self.current == len(self.source)

    def add_token_without_literal(self, token_type: TokenType):
        self.add_token(token_type, None)

    def add_token(self, token_type: TokenType, literal):
        text = self.source[self.start:self.current]
        self.tokens.append(Token(token_type, text, literal, self.line))

    def is_digit(self, c: str):
        return c.isdigit()

    def match(self, c: str) -> bool:
        if self.is_at_end():
            return False
        if self.peek() != c:
            return False
        self.advance()
        return True

    def peek(self):
        if self.is_at_end():
            return '\0'
        return self.source[self.current]

    def peek_next(self):
        if self.current + 1 >= len(self.source):
            return '\0'
        return self.source[self.current + 1]