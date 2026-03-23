from enum import Enum

from error_reporter import RuntimeException
from tokens import Token

class SymbolType(Enum):
    VAR = 0
    CONST = 1
    FUNC = 2

class Symbol:
    def __init__(self, type: SymbolType, value):
        self.type = type
        self.value = value


class Environment:
    def __init__(self):
        self.symbol_table: map[str, Symbol] = {}

    def declare_var(self, name: Token, value):
        self.symbol_table[name.lexeme] = Symbol(SymbolType.VAR, value)

    def declare_const(self, name: Token, value):
        self.symbol_table[name.lexeme] = Symbol(SymbolType.CONST, value)

    def define_function(self, name: Token, value):
        self.symbol_table[name.lexeme] = Symbol(SymbolType.FUNC, value)

    def get(self, name: Token):
        symbol: Symbol = self.symbol_table.get(name.lexeme)
        if symbol is None:
            raise RuntimeException(name, "var/const is not declared.")
        return symbol.value

    def assign(self, name: Token, value):
        if name.lexeme not in self.symbol_table:
            raise RuntimeException(name, "Used an undefined variable.")
        symbol = self.symbol_table.get(name.lexeme)
        if symbol.type == SymbolType.CONST:
            raise RuntimeException(name, "Cannot reassign a const.")
        symbol.value = value
