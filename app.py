import streamlit as st

from core.parser import parse_math_expression
from core.parameters import detect_parameters
from core.evaluator import (
    evaluate_2d_function,
    evaluate_surface_3d,
    evaluate_vector_field,
    evaluate_parametric_2d,
)
from core.constants import (
    DEFAULT_X_MIN,
    DEFAULT_X_MAX,
    DEFAULT_POINTS,
    DEFAULT_PARAMETER_MIN,
    DEFAULT_PARAMETER_MAX,
    DEFAULT_PARAMETER_VALUE,
    DEFAULT_PARAMETER_STEP,
)
from plots.plot_2d import create_2d_plot
from plots.plot_3d import create_surface_3d_plot
from plots.plot_vector_field import create_vector_field_plot
from plots.plot_parametric import create_parametric_2d_plot


st.set_page_config(
    page_title="Newton Lab Systems Graph",
    page_icon="📈",
    layout="wide",
)

st.title("Lab Graph")
st.subheader("Laboratorio visual de gráficas matemáticas")

st.write("Newton Lab Systems")


mode = st.sidebar.selectbox(
    "Modo de visualización",
    [
        "Función 2D: y = f(x)",
        "Curva paramétrica 2D: x(t), y(t)",
        "Superficie 3D: z = f(x,y)",
        "Campo direccional: y' = f(x,y)",
        "Retrato de fase: x' = P(x,y), y' = Q(x,y)",
    ],
)


def render_parameter_sliders(expressions):
    all_parameters = set()

    for expression in expressions:
        parameters = detect_parameters(expression)
        all_parameters.update(parameters)

    parameter_values = {}

    if all_parameters:
        st.sidebar.header("Parámetros detectados")

        for parameter in sorted(all_parameters):
            parameter_values[parameter] = st.sidebar.slider(
                label=parameter,
                min_value=float(DEFAULT_PARAMETER_MIN),
                max_value=float(DEFAULT_PARAMETER_MAX),
                value=float(DEFAULT_PARAMETER_VALUE),
                step=float(DEFAULT_PARAMETER_STEP),
            )

    return parameter_values


try:
    if mode == "Función 2D: y = f(x)":
        st.sidebar.header("Configuración 2D")

        expression_text = st.sidebar.text_input(
            "Función f(x)",
            value="a*sin(b*x)",
        )

        x_min = st.sidebar.number_input(
            "Valor mínimo de x",
            value=float(DEFAULT_X_MIN),
        )

        x_max = st.sidebar.number_input(
            "Valor máximo de x",
            value=float(DEFAULT_X_MAX),
        )

        points = st.sidebar.slider(
            "Resolución",
            min_value=100,
            max_value=5000,
            value=int(DEFAULT_POINTS),
            step=100,
        )

        if x_min >= x_max:
            st.error("El valor mínimo de x debe ser menor que el valor máximo de x.")
            st.stop()

        expression = parse_math_expression(expression_text)
        parameter_values = render_parameter_sliders([expression])

        x_values, y_values = evaluate_2d_function(
            expression=expression,
            x_min=x_min,
            x_max=x_max,
            points=points,
            parameter_values=parameter_values,
        )

        fig = create_2d_plot(
            x_values=x_values,
            y_values=y_values,
            expression_text=expression_text,
        )

        st.plotly_chart(fig, use_container_width=True)

        with st.expander("Información matemática"):
            st.write("Expresión interpretada:")
            st.latex(str(expression))

            if parameter_values:
                st.write("Parámetros actuales:")
                st.json(parameter_values)

    elif mode == "Curva paramétrica 2D: x(t), y(t)":
        st.sidebar.header("Curva paramétrica 2D")

        expression_x_text = st.sidebar.text_input(
            "x(t)",
            value="A*sin(a*t + d)",
        )

        expression_y_text = st.sidebar.text_input(
            "y(t)",
            value="B*sin(b*t)",
        )

        t_min = st.sidebar.number_input(
            "t mínimo",
            value=0.0,
        )

        t_max = st.sidebar.number_input(
            "t máximo",
            value=20.0,
        )

        points = st.sidebar.slider(
            "Resolución",
            min_value=200,
            max_value=8000,
            value=2000,
            step=100,
        )

        if t_min >= t_max:
            st.error("El valor mínimo de t debe ser menor que el valor máximo de t.")
            st.stop()

        expression_x = parse_math_expression(expression_x_text)
        expression_y = parse_math_expression(expression_y_text)

        parameter_values = render_parameter_sliders([expression_x, expression_y])

        t_values, x_values, y_values = evaluate_parametric_2d(
            expression_x=expression_x,
            expression_y=expression_y,
            t_min=t_min,
            t_max=t_max,
            points=points,
            parameter_values=parameter_values,
        )

        fig = create_parametric_2d_plot(
            t_values=t_values,
            x_values=x_values,
            y_values=y_values,
            x_expression_text=expression_x_text,
            y_expression_text=expression_y_text,
        )

        st.plotly_chart(fig, use_container_width=True)

        with st.expander("Información matemática"):
            st.write("Curva paramétrica interpretada:")
            st.latex("x(t) = " + str(expression_x))
            st.latex("y(t) = " + str(expression_y))

            if parameter_values:
                st.write("Parámetros actuales:")
                st.json(parameter_values)

    elif mode == "Superficie 3D: z = f(x,y)":
        st.sidebar.header("Configuración 3D")

        expression_text = st.sidebar.text_input(
            "Superficie z = f(x,y)",
            value="sin(x**2 + y**2)",
        )

        x_min = st.sidebar.number_input(
            "x mínimo",
            value=-5.0,
        )

        x_max = st.sidebar.number_input(
            "x máximo",
            value=5.0,
        )

        y_min = st.sidebar.number_input(
            "y mínimo",
            value=-5.0,
        )

        y_max = st.sidebar.number_input(
            "y máximo",
            value=5.0,
        )

        points = st.sidebar.slider(
            "Resolución de malla",
            min_value=20,
            max_value=200,
            value=80,
            step=10,
        )

        if x_min >= x_max or y_min >= y_max:
            st.error("Los valores mínimos deben ser menores que los máximos.")
            st.stop()

        expression = parse_math_expression(expression_text)
        parameter_values = render_parameter_sliders([expression])

        X, Y, Z = evaluate_surface_3d(
            expression=expression,
            x_min=x_min,
            x_max=x_max,
            y_min=y_min,
            y_max=y_max,
            points=points,
            parameter_values=parameter_values,
        )

        fig = create_surface_3d_plot(
            X=X,
            Y=Y,
            Z=Z,
            expression_text=expression_text,
        )

        st.plotly_chart(fig, use_container_width=True)

        with st.expander("Información matemática"):
            st.write("Superficie interpretada:")
            st.latex("z = " + str(expression))

            if parameter_values:
                st.write("Parámetros actuales:")
                st.json(parameter_values)

    elif mode == "Campo direccional: y' = f(x,y)":
        st.sidebar.header("Campo direccional")

        expression_text = st.sidebar.text_input(
            "Ecuación diferencial y' = f(x,y)",
            value="x - y",
        )

        x_min = st.sidebar.number_input(
            "x mínimo",
            value=-5.0,
        )

        x_max = st.sidebar.number_input(
            "x máximo",
            value=5.0,
        )

        y_min = st.sidebar.number_input(
            "y mínimo",
            value=-5.0,
        )

        y_max = st.sidebar.number_input(
            "y máximo",
            value=5.0,
        )

        points = st.sidebar.slider(
            "Cantidad de flechas",
            min_value=8,
            max_value=35,
            value=20,
            step=1,
        )

        if x_min >= x_max or y_min >= y_max:
            st.error("Los valores mínimos deben ser menores que los máximos.")
            st.stop()

        expression = parse_math_expression(expression_text)
        parameter_values = render_parameter_sliders([expression])

        expression_u = parse_math_expression("1")
        expression_v = expression

        X, Y, U, V = evaluate_vector_field(
            expression_u=expression_u,
            expression_v=expression_v,
            x_min=x_min,
            x_max=x_max,
            y_min=y_min,
            y_max=y_max,
            points=points,
            parameter_values=parameter_values,
        )

        fig = create_vector_field_plot(
            X=X,
            Y=Y,
            U=U,
            V=V,
            title=f"Campo direccional: y' = {expression_text}",
        )

        st.plotly_chart(fig, use_container_width=True)

        with st.expander("Información matemática"):
            st.write("Campo direccional interpretado:")
            st.latex("y' = " + str(expression))

            if parameter_values:
                st.write("Parámetros actuales:")
                st.json(parameter_values)

    elif mode == "Retrato de fase: x' = P(x,y), y' = Q(x,y)":
        st.sidebar.header("Retrato de fase")

        expression_p_text = st.sidebar.text_input(
            "x' = P(x,y)",
            value="y",
        )

        expression_q_text = st.sidebar.text_input(
            "y' = Q(x,y)",
            value="-x",
        )

        x_min = st.sidebar.number_input(
            "x mínimo",
            value=-5.0,
        )

        x_max = st.sidebar.number_input(
            "x máximo",
            value=5.0,
        )

        y_min = st.sidebar.number_input(
            "y mínimo",
            value=-5.0,
        )

        y_max = st.sidebar.number_input(
            "y máximo",
            value=5.0,
        )

        points = st.sidebar.slider(
            "Cantidad de flechas",
            min_value=8,
            max_value=35,
            value=22,
            step=1,
        )

        if x_min >= x_max or y_min >= y_max:
            st.error("Los valores mínimos deben ser menores que los máximos.")
            st.stop()

        expression_p = parse_math_expression(expression_p_text)
        expression_q = parse_math_expression(expression_q_text)

        parameter_values = render_parameter_sliders([expression_p, expression_q])

        X, Y, U, V = evaluate_vector_field(
            expression_u=expression_p,
            expression_v=expression_q,
            x_min=x_min,
            x_max=x_max,
            y_min=y_min,
            y_max=y_max,
            points=points,
            parameter_values=parameter_values,
        )

        fig = create_vector_field_plot(
            X=X,
            Y=Y,
            U=U,
            V=V,
            title=f"Retrato de fase: x' = {expression_p_text}, y' = {expression_q_text}",
        )

        st.plotly_chart(fig, use_container_width=True)

        with st.expander("Información matemática"):
            st.write("Sistema dinámico interpretado:")
            st.latex("x' = " + str(expression_p))
            st.latex("y' = " + str(expression_q))

            if parameter_values:
                st.write("Parámetros actuales:")
                st.json(parameter_values)

except Exception as error:
    st.error("No se pudo generar la visualización.")
    st.write("Revisa que las expresiones estén escritas correctamente.")
    st.exception(error)