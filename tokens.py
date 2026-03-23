from enum import Enum


class TokenType(Enum):
    # Single character
    PLUS = 0
    MINUS = 1
    EQUAL = 2
    STAR = 3
    SLASH = 4
    KARAT = 5
    LEFT_PAREN = 6
    RIGHT_PAREN = 7

    NUMBER = 8
    IDENTIFIER = 9

    EOF = 10

    CONST = 11
    VAR = 12

    STAR_EQUAL = 13
    PLUS_EQUAL = 14
    MINUS_EQUAL = 15
    SLASH_EQUAL = 16

    NEW_LINE = 17

class Token:
    def __init__(self, token_type: TokenType, lexeme: str, literal, line: int):
        self.token_type = token_type
        self.lexeme = lexeme
        self.literal = literal
        self.line = line