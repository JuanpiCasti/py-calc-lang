import sys
from pathlib import Path


def define_visitor(f, base_name, types):
    f.write(f"class {base_name}Visitor(ABC):\n")
    for type in types:
        class_name = type.split("|")[0].strip()
        f.write("\t@abstractmethod\n")
        f.write(f"\tdef visit_{class_name.lower()}_{base_name.lower()}(self, expr: {class_name}):\n")
        f.write("\t\tpass\n")


def define_ast(output_dir: str, base_name: str, types: list[str], extra_imports: list[str] = None):
    path = Path(output_dir) / (base_name.lower() + ".py")
    f = open(path, "w")
    f.write("from abc import ABC, abstractmethod\n")
    f.write("from dataclasses import dataclass\n")
    f.write("from tokens import Token\n")
    f.write("from typing import Any\n")
    if extra_imports:
        for imp in extra_imports:
            f.write(f"{imp}\n")

    f.write("@dataclass\n")
    f.write(f"class {base_name}(ABC):\n")
    f.write("\tdef accept(self, visitor):\n")
    f.write("\t\tpass\n")

    for type in types:
        class_name = type.split("|")[0].strip()
        fields = type.split("|")[1].strip().split(",")
        define_type(f, base_name, class_name, fields)

    define_visitor(f, base_name, types)

def define_type(f, base_name: str, class_name: str, fields: list[str]):
    f.write("@dataclass\n")
    f.write(f"class {class_name}({base_name}):\n")
    for field in fields:
        field_name = field.split(":")[0].strip()
        field_type = field.split(":")[1].strip()
        f.write(f"\t{field_name}: {field_type}\n")
    f.write("\tdef accept(self, visitor):\n")
    f.write(f"\t\treturn visitor.visit_{class_name.lower()}_{base_name.lower()}(self)\n")

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "."
    define_ast(path, "Expr", [
        "Binary     | left:       Expr,   operator: Token, right: Expr",
        "Grouping   | expression: Expr",
        "Literal    | value:      Any",
        "Unary      | operator:   Token,  right:    Expr",
        "NamedValue | name:      Token",
        "Assignment | name:       Token,  expr:     Expr",
        "Call       | callee:     Expr,  leftParen: Token, argument: Expr",
    ])
    define_ast(path, "Stmt", extra_imports=["from expr import Expr"], types=[
        "ExprStmt | expr: Expr",
        "Var      | name: Token, initializer: Expr",
        "Const    | name: Token, initializer: Expr"
    ])


if __name__ == "__main__":
    main()