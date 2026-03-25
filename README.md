# Calculator Language

This is a reimplementation of https://github.com/JuanpiCasti/flex-bison-calculator from scratch, following the contents of [Crafting Interpreters](https://craftinginterpreters.com/).

## Quickstart

First, generate the AST classes:

```bash
python generate_ast.py .
# or
uv run generate_ast.py .
```

Then run the interactive REPL:

```bash
python main.py
# or
uv run main.py
```

Or run a source file:

```bash
python main.py <file>
# or
uv run main.py <file>
```

## Language Features

### Arithmetic
```
> 2 + 3 * 4
14
> (2 + 3) * 4
20
> 2 ^ 10
1024
> -5 + 3
-2
```

### Variables and constants
```
> var x = 10
> x + 5
15
> x *= 2
> x
20
> const pi = 3.14159
> pi
3.14159
```

### Built-in functions
```
> sqrt(16)
4
> sin(0)
0
> log(1)
0
```

## BNF Grammar

The subscript `opt` denotes optional elements.

```
/Calculator:
        StatementList_opt exit

StatementList:
        StatementList Statement
        Statement

Statement:
        Declaration
        Identifier
        Expression

Declaration:
        Var Identifier
        Var Identifier = Expression
        Const Identifier = Expression

Identifier:
        Letter
        Identifier Letter
        Identifier Digit

Letter: one of
        a b c d e f g h i j k l m n o p q r s t u v w x y z
        A B C D E F G H I J K L M N O P Q R S T U V W X Y Z

Digit: one of
        0 1 2 3 4 5 6 7 8 9

Number:
        Integer
        Decimal

Integer:
        Digit
        Integer Digit

Decimal:
        Integer . Integer_opt ExponentialPart_opt
        Integer_opt . Integer ExponentialPart_opt
        Integer ExponentialPart
        Integer .

ExponentialPart:
        e Sign_opt Integer
        E Sign_opt Integer

Sign: one of
        + -

Expression:
        Identifier AssignmentOperator Expression
        AdditiveExpression

AssignmentOperator: one of
        = *= /= += -=

AdditiveExpression:
        MultiplicativeExpression
        AdditiveExpression + MultiplicativeExpression
        AdditiveExpression - MultiplicativeExpression

MultiplicativeExpression:
        UnaryExpression
        MultiplicativeExpression * UnaryExpression
        MultiplicativeExpression / UnaryExpression

UnaryExpression:
        ExponentialExpression
        - UnaryExpression

ExponentialExpression:
        PrimaryExpression
        PrimaryExpression ^ ExponentialExpression

PrimaryExpression:
        Function ( AdditiveExpression )
        Identifier
        Number
        ( Expression )

Function: one of
        sin cos tan asin acos atan sqrt log
```
