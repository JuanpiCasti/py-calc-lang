from expr import Binary, Grouping, Literal, Unary
from expr import Visitor, Expr
from tokens import Token, TokenType

class RpnPrinter(Visitor):
    def print(self, expr: Expr):
        return expr.accept(self)
    def visit_binary_expr(self, expr: Binary):
        return f"{expr.left.accept(self)} {expr.right.accept(self)} {expr.operator.lexeme}"

    def visit_grouping_expr(self, expr: Grouping):
        return f"{expr.expression.accept(self)}"

    def visit_literal_expr(self, expr: Literal):
        return f"{expr.value}"

    def visit_unary_expr(self, expr: Unary):
        return f"{expr.right.accept(self)} {expr.operator.lexeme}"

def main():
    printer = RpnPrinter()
    expression = Binary(
        Binary(
            Literal(1),
            Token(TokenType.PLUS, "+", None, 1),
            Literal(2)
        ),
        Token(TokenType.STAR, "*", None, 1),
        Binary(
            Literal(4),
            Token(TokenType.MINUS, "-", None, 1),
            Literal(3)
        )
    )
    print(printer.print(expression))

if __name__ == "__main__":
    main()
