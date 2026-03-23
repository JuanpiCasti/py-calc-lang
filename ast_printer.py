from expr import Binary, Grouping, Literal, Unary

from expr import Visitor, Expr
from tokens import Token, TokenType


class AstPrinter(Visitor):

    def print(self, expr: Expr):
        return expr.accept(self)

    def visit_binary_expr(self, expr: Binary):
        return self.parenthesize(expr.operator.lexeme, expr.left, expr.right)

    def visit_grouping_expr(self, expr: Grouping):
        return self.parenthesize("group", expr.expression)

    def visit_literal_expr(self, expr: Literal):
        if expr.value is None:
            return ""
        return str(expr.value)

    def visit_unary_expr(self, expr: Unary):
        return self.parenthesize(expr.operator.lexeme, expr.right)

    def parenthesize(self, name: str, *exprs:list[Expr]) -> str:
        result = f"({name}"
        for e in exprs:
            result += (" " + e.accept(self))
        return result + ")"

def main():
    printer = AstPrinter()
    expression = Binary(
        Unary(
            Token(TokenType.MINUS, "-", None, 1),
            Literal(123)
        ),
        Token(TokenType.STAR, "*", None, 1),
        Grouping(Literal(45.67))
    )
    print(printer.print(expression))

if __name__ == "__main__":
    main()