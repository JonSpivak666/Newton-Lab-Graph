import numpy as np
import sympy as sp


def build_numeric_function(expression, variable_name="x", parameter_values=None):
    if parameter_values is None:
        parameter_values = {}

    variable = sp.Symbol(variable_name)
    substituted_expression = expression.subs(parameter_values)
    numeric_function = sp.lambdify(variable, substituted_expression, modules=["numpy"])

    return numeric_function


def evaluate_2d_function(expression, x_min, x_max, points, parameter_values=None):
    x_values = np.linspace(x_min, x_max, points)

    numeric_function = build_numeric_function(
        expression=expression,
        variable_name="x",
        parameter_values=parameter_values,
    )

    y_values = numeric_function(x_values)

    if np.isscalar(y_values):
        y_values = np.full_like(x_values, y_values, dtype=float)

    return x_values, y_values


def evaluate_surface_3d(expression, x_min, x_max, y_min, y_max, points, parameter_values=None):
    if parameter_values is None:
        parameter_values = {}

    x = sp.Symbol("x")
    y = sp.Symbol("y")

    x_values = np.linspace(x_min, x_max, points)
    y_values = np.linspace(y_min, y_max, points)

    X, Y = np.meshgrid(x_values, y_values)

    substituted_expression = expression.subs(parameter_values)
    numeric_function = sp.lambdify((x, y), substituted_expression, modules=["numpy"])

    Z = numeric_function(X, Y)

    if np.isscalar(Z):
        Z = np.full_like(X, Z, dtype=float)

    return X, Y, Z


def evaluate_vector_field(expression_u, expression_v, x_min, x_max, y_min, y_max, points, parameter_values=None):
    if parameter_values is None:
        parameter_values = {}

    x = sp.Symbol("x")
    y = sp.Symbol("y")

    x_values = np.linspace(x_min, x_max, points)
    y_values = np.linspace(y_min, y_max, points)

    X, Y = np.meshgrid(x_values, y_values)

    expression_u = expression_u.subs(parameter_values)
    expression_v = expression_v.subs(parameter_values)

    function_u = sp.lambdify((x, y), expression_u, modules=["numpy"])
    function_v = sp.lambdify((x, y), expression_v, modules=["numpy"])

    U = function_u(X, Y)
    V = function_v(X, Y)

    if np.isscalar(U):
        U = np.full_like(X, U, dtype=float)

    if np.isscalar(V):
        V = np.full_like(Y, V, dtype=float)

    magnitude = np.sqrt(U**2 + V**2)
    magnitude[magnitude == 0] = 1

    U_normalized = U / magnitude
    V_normalized = V / magnitude

    return X, Y, U_normalized, V_normalized

def evaluate_parametric_2d(expression_x, expression_y, t_min, t_max, points, parameter_values=None):
    if parameter_values is None:
        parameter_values = {}

    t = sp.Symbol("t")

    t_values = np.linspace(t_min, t_max, points)

    expression_x = expression_x.subs(parameter_values)
    expression_y = expression_y.subs(parameter_values)

    function_x = sp.lambdify(t, expression_x, modules=["numpy"])
    function_y = sp.lambdify(t, expression_y, modules=["numpy"])

    x_values = function_x(t_values)
    y_values = function_y(t_values)

    if np.isscalar(x_values):
        x_values = np.full_like(t_values, x_values, dtype=float)

    if np.isscalar(y_values):
        y_values = np.full_like(t_values, y_values, dtype=float)

    return t_values, x_values, y_values

def evaluate_parametric_3d(expression_x, expression_y, expression_z, t_min, t_max, points, parameter_values=None):
    if parameter_values is None:
        parameter_values = {}

    t = sp.Symbol("t")
    t_values = np.linspace(t_min, t_max, points)

    expression_x = expression_x.subs(parameter_values)
    expression_y = expression_y.subs(parameter_values)
    expression_z = expression_z.subs(parameter_values)

    function_x = sp.lambdify(t, expression_x, modules=["numpy"])
    function_y = sp.lambdify(t, expression_y, modules=["numpy"])
    function_z = sp.lambdify(t, expression_z, modules=["numpy"])

    x_values = function_x(t_values)
    y_values = function_y(t_values)
    z_values = function_z(t_values)

    if np.isscalar(x_values):
        x_values = np.full_like(t_values, x_values, dtype=float)

    if np.isscalar(y_values):
        y_values = np.full_like(t_values, y_values, dtype=float)

    if np.isscalar(z_values):
        z_values = np.full_like(t_values, z_values, dtype=float)

    return t_values, x_values, y_values, z_values


def evaluate_vector_field_3d(expression_u, expression_v, expression_w, x_min, x_max, y_min, y_max, z_min, z_max, points, parameter_values=None):
    if parameter_values is None:
        parameter_values = {}

    x = sp.Symbol("x")
    y = sp.Symbol("y")
    z = sp.Symbol("z")

    x_values = np.linspace(x_min, x_max, points)
    y_values = np.linspace(y_min, y_max, points)
    z_values = np.linspace(z_min, z_max, points)

    X, Y, Z = np.meshgrid(x_values, y_values, z_values)

    expression_u = expression_u.subs(parameter_values)
    expression_v = expression_v.subs(parameter_values)
    expression_w = expression_w.subs(parameter_values)

    function_u = sp.lambdify((x, y, z), expression_u, modules=["numpy"])
    function_v = sp.lambdify((x, y, z), expression_v, modules=["numpy"])
    function_w = sp.lambdify((x, y, z), expression_w, modules=["numpy"])

    U = function_u(X, Y, Z)
    V = function_v(X, Y, Z)
    W = function_w(X, Y, Z)

    if np.isscalar(U):
        U = np.full_like(X, U, dtype=float)

    if np.isscalar(V):
        V = np.full_like(Y, V, dtype=float)

    if np.isscalar(W):
        W = np.full_like(Z, W, dtype=float)

    magnitude = np.sqrt(U**2 + V**2 + W**2)
    magnitude[magnitude == 0] = 1

    U = U / magnitude
    V = V / magnitude
    W = W / magnitude

    return X, Y, Z, U, V, W


def evaluate_contour_2d(expression, x_min, x_max, y_min, y_max, points, parameter_values=None):
    if parameter_values is None:
        parameter_values = {}

    x = sp.Symbol("x")
    y = sp.Symbol("y")

    x_values = np.linspace(x_min, x_max, points)
    y_values = np.linspace(y_min, y_max, points)

    X, Y = np.meshgrid(x_values, y_values)

    expression = expression.subs(parameter_values)
    function = sp.lambdify((x, y), expression, modules=["numpy"])

    Z = function(X, Y)

    if np.isscalar(Z):
        Z = np.full_like(X, Z, dtype=float)

    return X, Y, Z


def evaluate_implicit_surface(expression, x_min, x_max, y_min, y_max, z_min, z_max, points, parameter_values=None):
    if parameter_values is None:
        parameter_values = {}

    x = sp.Symbol("x")
    y = sp.Symbol("y")
    z = sp.Symbol("z")

    x_values = np.linspace(x_min, x_max, points)
    y_values = np.linspace(y_min, y_max, points)
    z_values = np.linspace(z_min, z_max, points)

    X, Y, Z = np.meshgrid(x_values, y_values, z_values)

    expression = expression.subs(parameter_values)
    function = sp.lambdify((x, y, z), expression, modules=["numpy"])

    F = function(X, Y, Z)

    if np.isscalar(F):
        F = np.full_like(X, F, dtype=float)

    return X, Y, Z, F