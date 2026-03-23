from re import match

from error_reporter import ErrorReporter
from expr import Binary, Unary, Grouping, Literal, NamedValue, Assignment, Call
from stmt import Expr, Var, Const, ExprStmt
from tokens import Token, TokenType


class ParseError(Exception):
    pass


class Parser:
    def __init__(self, tokens: list[Token], error_reporter: ErrorReporter):
        self.tokens = tokens
        self.current = 0
        self.error_reporter = error_reporter

    def parse(self):
        statements = []
        while not self.is_at_end():
            while self.match(TokenType.NEW_LINE):
                pass
            if not self.is_at_end():
                statements.append(self.declaration())
        return statements

    def declaration(self):
        try:
            if self.match(TokenType.VAR):
                return self.var_declaration()
            elif self.match(TokenType.CONST):
                return self.const_declaration()

            return self.statement()
        except ParseError as e:
            self.synchronize()
            return None

    def var_declaration(self):
        name = self.consume(TokenType.IDENTIFIER, "Invalid identifier.")
        initializer = None
        if self.match(TokenType.EQUAL):
            initializer = self.expression()
        self.consume(TokenType.NEW_LINE, "Declarations must end with a new line.")
        return Var(name, initializer)

    def const_declaration(self):
        name = self.consume(TokenType.IDENTIFIER, "Invalid identifier.")
        self.consume(TokenType.EQUAL, "Consts must be given an initializing value.")
        initializer = self.expression()
        self.consume(TokenType.NEW_LINE, "Const declaration must finish with new line.")
        return Const(name, initializer)

    def statement(self):
        expr = self.assignment()
        self.consume(TokenType.NEW_LINE, "Statements must finish with new line.")
        return ExprStmt(expr)

    def assignment(self):
        expr = self.expression()
        if self.match(TokenType.EQUAL):
            equals = self.previous()
            value = self.assignment()
            if isinstance(expr, NamedValue):
                name = expr.name
                return Assignment(name, value)
            self.error_reporter.error(equals, "Not a valid assignment target.")
        return expr

    def expression(self):
        expr = self.term()
        while self.match(TokenType.MINUS, TokenType.PLUS):
            operator = self.previous()
            right = self.term()
            expr = Binary(expr, operator, right)
        return expr


    def term(self):
        expr = self.exp()
        while self.match(TokenType.SLASH, TokenType.STAR):
            operator = self.previous()
            right = self.exp()
            expr = Binary(expr, operator, right)
        return expr

    def exp(self):
        if self.match(TokenType.MINUS):
            operator = self.previous()
            right = self.factor()
            return Unary(operator, right)
        return self.factor()

    def factor(self):
        expr = self.call()
        while self.match(TokenType.KARAT):
            operator = self.previous()
            right = self.call()
            expr = Binary(expr, operator, right)
        return expr

    def call(self):
        expr = self.primary()
        if self.match(TokenType.LEFT_PAREN):
            expr = self.finish_call(expr)
        return expr

    def finish_call(self, expr):
        arg = self.expression()
        paren = self.consume(TokenType.RIGHT_PAREN, "')' expected after argument.")
        return Call(expr, paren, arg)

    def primary(self):
        if self.match(TokenType.NUMBER):
            return Literal(self.previous().literal)
        if self.match(TokenType.LEFT_PAREN):
            expr = self.expression()
            self.consume(TokenType.RIGHT_PAREN, "')' expected after '('")
            return Grouping(expr)
        if self.match(TokenType.IDENTIFIER):
            return NamedValue(self.previous())
        raise self.error(self.peek(), "Expression expected.")

    def previous(self) -> Token:
        return self.tokens[self.current - 1]

    def peek(self):
        return self.tokens[self.current]

    def advance(self) -> Token:
        if not self.is_at_end():
            self.current += 1
        return self.previous()

    def is_at_end(self):
        return self.peek().token_type == TokenType.EOF

    def match(self, *args: TokenType) -> bool:
        for token_type in args:
            if self.peek().token_type == token_type:
                self.advance()
                return True
        return False

    def check(self, token_type: TokenType) -> bool:
        if self.is_at_end():
            return False
        return self.peek().token_type == token_type

    def consume(self, token_type: TokenType, error_message: str):
        if self.check(token_type):
            return self.advance()
        raise self.error(self.peek(), error_message)

    def error(self, token: Token, msg: str):
        self.error_reporter.error(token, msg)
        return ParseError()

    def synchronize(self):
        self.advance()
        while not self.is_at_end():
            if self.previous().token_type == TokenType.NEW_LINE:
                return
            self.advance()

