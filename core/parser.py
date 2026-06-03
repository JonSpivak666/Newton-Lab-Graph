import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
    convert_xor,
)


def parse_math_expression(expression_text: str):
    transformations = (
        standard_transformations
        + (implicit_multiplication_application, convert_xor)
    )

    expression = parse_expr(
        expression_text,
        transformations=transformations,
        evaluate=True,
    )

    return expression


def get_symbols(expression):
    return sorted(expression.free_symbols, key=lambda symbol: symbol.name)


def get_symbol_names(expression):
    return [symbol.name for symbol in get_symbols(expression)]