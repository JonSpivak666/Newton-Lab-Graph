from core.constants import RESERVED_VARIABLES


def detect_parameters(expression):
    symbols = expression.free_symbols

    parameters = [
        symbol.name
        for symbol in symbols
        if symbol.name not in RESERVED_VARIABLES
    ]

    return sorted(parameters)