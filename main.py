import sys

from environment import Environment
from error_reporter import ErrorReporter
from interpreter import Interpreter
from parser import Parser
from scanner import Scanner
from tokens import Token, TokenType


def stringify(value):
    if type(value) == float:
        s = str(value)
        if s.endswith(".0"):
            return s[0:len(s)-2]
    return str(value)

interpreter = Interpreter(ErrorReporter(), Environment())
def run(source):
    s = Scanner(source, ErrorReporter())
    tokens = s.scan_tokens()
    parser_error_reporter = ErrorReporter()
    p = Parser(tokens, parser_error_reporter)
    program = p.parse()
    if parser_error_reporter.had_error:
        return
    interpreter.interpret(program)


def run_file(file_path):
    with open(file_path, 'r') as f:
        run(f.read())

def run_prompt():
    while True:
        user_input = input("> ") + '\n'
        run(user_input)

def main():
    args = sys.argv
    if len(args) >= 2:
        run_file(args[1])
    else:
        run_prompt()


if __name__ == "__main__":
    main()
