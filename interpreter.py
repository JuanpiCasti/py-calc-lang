import math

from callable import Function
from environment import Environment
from error_reporter import ErrorReporter, RuntimeException
from expr import ExprVisitor, Unary, Literal, Grouping, Binary, Expr, Assignment, NamedValue, Call
from stmt import StmtVisitor, Const, Var, Stmt, ExprStmt
from tokens import TokenType, Token


class Interpreter(ExprVisitor, StmtVisitor):
    def visit_call_expr(self, expr: Call):
        func = self.evaluate(expr.callee)
        if type(func) is not Function:
            self.error_reporter.runtime_error(RuntimeException(expr.leftParen, "Can only call functions."))
        argument = self.evaluate(expr.argument)
        return func.call(argument)


    def visit_exprstmt_stmt(self, expr: ExprStmt):
        print(self.evaluate(expr.expr))

    def __init__(self, error_reporter: ErrorReporter, environment: Environment):
        self.error_reporter = error_reporter
        self.env = environment
        self.env.define_function(
            Token(TokenType.IDENTIFIER, "sin", None, None),
            Function(math.sin)
        )
        self.env.define_function(
            Token(TokenType.IDENTIFIER, "cos", None, None),
            Function(math.cos)
        )
        self.env.define_function(
            Token(TokenType.IDENTIFIER, "tan", None, None),
            Function(math.tan)
        )
        self.env.define_function(
            Token(TokenType.IDENTIFIER, "asin", None, None),
            Function(math.asin)
        )
        self.env.define_function(
            Token(TokenType.IDENTIFIER, "acos", None, None),
            Function(math.acos)
        )
        self.env.define_function(
            Token(TokenType.IDENTIFIER, "atan", None, None),
            Function(math.atan)
        )
        self.env.define_function(
            Token(TokenType.IDENTIFIER, "sqrt", None, None),
            Function(math.sqrt)
        )
        self.env.declare_const(
            Token(TokenType.IDENTIFIER, "pi", math.pi, None),
            math.pi
        )
        self.env.declare_const(
            Token(TokenType.IDENTIFIER, "e", math.e, None),
            math.e
       )

    def visit_namedvalue_expr(self, expr: NamedValue):
        return self.env.get(expr.name)

    def visit_assignment_expr(self, expr: Assignment):
        self.env.assign(expr.name, self.evaluate(expr.expr))

    def visit_var_stmt(self, expr: Var):
        value = None
        if expr.initializer is not None:
            value = self.evaluate(expr.initializer)
        self.env.declare_var(expr.name, value)

    def visit_const_stmt(self, expr: Const):
        value = None
        if expr.initializer is not None:
            value = self.evaluate(expr.initializer)
        self.env.declare_const(expr.name, value)

    def interpret(self, program: list[Stmt]):
        try:
            for s in program:
                self.execute(s)
        except RuntimeException as e:
            self.error_reporter.runtime_error(e)



    def execute(self, stmt: Stmt):
        stmt.accept(self)

    def evaluate(self, expr: Expr):
        return expr.accept(self)

    def visit_binary_expr(self, expr: Binary):
        operator = expr.operator.token_type
        left = self.evaluate(expr.left)
        right = self.evaluate(expr.right)
        if not isinstance(left, float) or not isinstance(right, float):
            raise RuntimeException(expr.operator, "operands must be numbers.")
        if operator == TokenType.PLUS:
            return left + right
        elif operator == TokenType.MINUS:
            return left - right
        elif operator == TokenType.STAR:
            return left * right
        elif operator == TokenType.SLASH:
            return left / right
        elif operator == TokenType.KARAT:
            return left ** right
        return None

    def visit_grouping_expr(self, expr: Grouping):
        return self.evaluate(expr.expression)

    def visit_literal_expr(self, expr: Literal):
        return expr.value

    def visit_unary_expr(self, expr: Unary):
        operator = expr.operator
        if operator == TokenType.MINUS:
            return -self.evaluate(expr.right)
        return None

