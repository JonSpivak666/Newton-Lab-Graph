import streamlit as st

from core.parser import parse_math_expression
from core.parameters import detect_parameters
from core.evaluator import (
    evaluate_2d_function,
    evaluate_surface_3d,
    evaluate_vector_field,
    evaluate_parametric_2d,
    evaluate_parametric_3d,
    evaluate_vector_field_3d,
    evaluate_contour_2d,
    evaluate_implicit_surface,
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
from plots.plot_parametric_3d import create_parametric_3d_plot
from plots.plot_vector_field_3d import create_vector_field_3d_plot
from plots.plot_contour import create_contour_plot
from plots.plot_implicit_surface import create_implicit_surface_plot
from utils.export_gif import export_rotating_gif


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
        "Curva paramétrica 3D: x(t), y(t), z(t)",
        "Superficie 3D: z = f(x,y)",
        "Curvas de nivel: f(x,y)",
        "Superficie implícita: F(x,y,z)=c",
        "Campo direccional: y' = f(x,y)",
        "Retrato de fase: x' = P(x,y), y' = Q(x,y)",
        "Campo vectorial 3D: F(x,y,z)",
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


def render_gif_download(fig, filename):
    st.divider()
    st.write("Exportación GIF")

    if st.button("Generar GIF rotatorio"):
        with st.spinner("Generando GIF. Esto puede tardar unos segundos."):
            gif_bytes = export_rotating_gif(
                fig=fig,
                filename=filename,
                frames=36,
                duration=0.08,
            )

        st.download_button(
            label="Descargar GIF",
            data=gif_bytes,
            file_name=filename,
            mime="image/gif",
        )


try:
    if mode == "Función 2D: y = f(x)":
        st.sidebar.header("Configuración 2D")

        expression_text = st.sidebar.text_input(
            "Función f(x)",
            value="a*sin(b*x)",
        )

        x_min = st.sidebar.number_input("Valor mínimo de x", value=float(DEFAULT_X_MIN))
        x_max = st.sidebar.number_input("Valor máximo de x", value=float(DEFAULT_X_MAX))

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
            st.latex("f(x) = " + str(expression))
            if parameter_values:
                st.json(parameter_values)

    elif mode == "Curva paramétrica 2D: x(t), y(t)":
        st.sidebar.header("Curva paramétrica 2D")

        expression_x_text = st.sidebar.text_input("x(t)", value="A*sin(a*t + d)")
        expression_y_text = st.sidebar.text_input("y(t)", value="B*sin(b*t)")

        t_min = st.sidebar.number_input("t mínimo", value=0.0)
        t_max = st.sidebar.number_input("t máximo", value=20.0)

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
            st.latex("x(t) = " + str(expression_x))
            st.latex("y(t) = " + str(expression_y))
            if parameter_values:
                st.json(parameter_values)

    elif mode == "Curva paramétrica 3D: x(t), y(t), z(t)":
        st.sidebar.header("Curva paramétrica 3D")

        expression_x_text = st.sidebar.text_input("x(t)", value="cos(t)")
        expression_y_text = st.sidebar.text_input("y(t)", value="sin(t)")
        expression_z_text = st.sidebar.text_input("z(t)", value="0.1*t")

        t_min = st.sidebar.number_input("t mínimo", value=0.0)
        t_max = st.sidebar.number_input("t máximo", value=40.0)

        points = st.sidebar.slider(
            "Resolución",
            min_value=300,
            max_value=10000,
            value=3000,
            step=100,
        )

        if t_min >= t_max:
            st.error("El valor mínimo de t debe ser menor que el valor máximo de t.")
            st.stop()

        expression_x = parse_math_expression(expression_x_text)
        expression_y = parse_math_expression(expression_y_text)
        expression_z = parse_math_expression(expression_z_text)

        parameter_values = render_parameter_sliders(
            [expression_x, expression_y, expression_z]
        )

        t_values, x_values, y_values, z_values = evaluate_parametric_3d(
            expression_x=expression_x,
            expression_y=expression_y,
            expression_z=expression_z,
            t_min=t_min,
            t_max=t_max,
            points=points,
            parameter_values=parameter_values,
        )

        fig = create_parametric_3d_plot(
            t_values=t_values,
            x_values=x_values,
            y_values=y_values,
            z_values=z_values,
            x_text=expression_x_text,
            y_text=expression_y_text,
            z_text=expression_z_text,
        )

        st.plotly_chart(fig, use_container_width=True)
        render_gif_download(fig, "curva_parametrica_3d.gif")

        with st.expander("Información matemática"):
            st.latex("x(t) = " + str(expression_x))
            st.latex("y(t) = " + str(expression_y))
            st.latex("z(t) = " + str(expression_z))
            if parameter_values:
                st.json(parameter_values)

    elif mode == "Superficie 3D: z = f(x,y)":
        st.sidebar.header("Configuración 3D")

        expression_text = st.sidebar.text_input(
            "Superficie z = f(x,y)",
            value="sin(x**2 + y**2)",
        )

        x_min = st.sidebar.number_input("x mínimo", value=-5.0)
        x_max = st.sidebar.number_input("x máximo", value=5.0)
        y_min = st.sidebar.number_input("y mínimo", value=-5.0)
        y_max = st.sidebar.number_input("y máximo", value=5.0)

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
        render_gif_download(fig, "superficie_3d.gif")

        with st.expander("Información matemática"):
            st.latex("z = " + str(expression))
            if parameter_values:
                st.json(parameter_values)

    elif mode == "Curvas de nivel: f(x,y)":
        st.sidebar.header("Curvas de nivel")

        expression_text = st.sidebar.text_input(
            "Función f(x,y)",
            value="sin(x**2 + y**2)",
        )

        x_min = st.sidebar.number_input("x mínimo", value=-5.0)
        x_max = st.sidebar.number_input("x máximo", value=5.0)
        y_min = st.sidebar.number_input("y mínimo", value=-5.0)
        y_max = st.sidebar.number_input("y máximo", value=5.0)

        points = st.sidebar.slider(
            "Resolución",
            min_value=50,
            max_value=400,
            value=150,
            step=10,
        )

        if x_min >= x_max or y_min >= y_max:
            st.error("Los valores mínimos deben ser menores que los máximos.")
            st.stop()

        expression = parse_math_expression(expression_text)
        parameter_values = render_parameter_sliders([expression])

        X, Y, Z = evaluate_contour_2d(
            expression=expression,
            x_min=x_min,
            x_max=x_max,
            y_min=y_min,
            y_max=y_max,
            points=points,
            parameter_values=parameter_values,
        )

        fig = create_contour_plot(
            X=X,
            Y=Y,
            Z=Z,
            expression_text=expression_text,
        )

        st.plotly_chart(fig, use_container_width=True)

        with st.expander("Información matemática"):
            st.latex("f(x,y) = " + str(expression))
            if parameter_values:
                st.json(parameter_values)

    elif mode == "Superficie implícita: F(x,y,z)=c":
        st.sidebar.header("Superficie implícita")

        expression_text = st.sidebar.text_input(
            "F(x,y,z)",
            value="x**2 + y**2 + z**2",
        )

        level = st.sidebar.number_input("Nivel c", value=4.0)

        x_min = st.sidebar.number_input("x mínimo", value=-3.0)
        x_max = st.sidebar.number_input("x máximo", value=3.0)
        y_min = st.sidebar.number_input("y mínimo", value=-3.0)
        y_max = st.sidebar.number_input("y máximo", value=3.0)
        z_min = st.sidebar.number_input("z mínimo", value=-3.0)
        z_max = st.sidebar.number_input("z máximo", value=3.0)

        points = st.sidebar.slider(
            "Resolución volumétrica",
            min_value=20,
            max_value=70,
            value=35,
            step=5,
        )

        if x_min >= x_max or y_min >= y_max or z_min >= z_max:
            st.error("Los valores mínimos deben ser menores que los máximos.")
            st.stop()

        expression = parse_math_expression(expression_text)
        parameter_values = render_parameter_sliders([expression])

        X, Y, Z, F = evaluate_implicit_surface(
            expression=expression,
            x_min=x_min,
            x_max=x_max,
            y_min=y_min,
            y_max=y_max,
            z_min=z_min,
            z_max=z_max,
            points=points,
            parameter_values=parameter_values,
        )

        fig = create_implicit_surface_plot(
            X=X,
            Y=Y,
            Z=Z,
            F=F,
            expression_text=expression_text,
            level=level,
        )

        st.plotly_chart(fig, use_container_width=True)
        render_gif_download(fig, "superficie_implicita.gif")

        with st.expander("Información matemática"):
            st.latex(str(expression) + " = " + str(level))
            if parameter_values:
                st.json(parameter_values)

    elif mode == "Campo direccional: y' = f(x,y)":
        st.sidebar.header("Campo direccional")

        expression_text = st.sidebar.text_input(
            "Ecuación diferencial y' = f(x,y)",
            value="x - y",
        )

        x_min = st.sidebar.number_input("x mínimo", value=-5.0)
        x_max = st.sidebar.number_input("x máximo", value=5.0)
        y_min = st.sidebar.number_input("y mínimo", value=-5.0)
        y_max = st.sidebar.number_input("y máximo", value=5.0)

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
            st.latex("y' = " + str(expression))
            if parameter_values:
                st.json(parameter_values)

    elif mode == "Retrato de fase: x' = P(x,y), y' = Q(x,y)":
        st.sidebar.header("Retrato de fase")

        expression_p_text = st.sidebar.text_input("x' = P(x,y)", value="y")
        expression_q_text = st.sidebar.text_input("y' = Q(x,y)", value="-x")

        x_min = st.sidebar.number_input("x mínimo", value=-5.0)
        x_max = st.sidebar.number_input("x máximo", value=5.0)
        y_min = st.sidebar.number_input("y mínimo", value=-5.0)
        y_max = st.sidebar.number_input("y máximo", value=5.0)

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
            st.latex("x' = " + str(expression_p))
            st.latex("y' = " + str(expression_q))
            if parameter_values:
                st.json(parameter_values)

    elif mode == "Campo vectorial 3D: F(x,y,z)":
        st.sidebar.header("Campo vectorial 3D")

        expression_u_text = st.sidebar.text_input("u(x,y,z)", value="-y")
        expression_v_text = st.sidebar.text_input("v(x,y,z)", value="x")
        expression_w_text = st.sidebar.text_input("w(x,y,z)", value="0.5*z")

        x_min = st.sidebar.number_input("x mínimo", value=-3.0)
        x_max = st.sidebar.number_input("x máximo", value=3.0)
        y_min = st.sidebar.number_input("y mínimo", value=-3.0)
        y_max = st.sidebar.number_input("y máximo", value=3.0)
        z_min = st.sidebar.number_input("z mínimo", value=-3.0)
        z_max = st.sidebar.number_input("z máximo", value=3.0)

        points = st.sidebar.slider(
            "Cantidad de conos por eje",
            min_value=3,
            max_value=12,
            value=6,
            step=1,
        )

        if x_min >= x_max or y_min >= y_max or z_min >= z_max:
            st.error("Los valores mínimos deben ser menores que los máximos.")
            st.stop()

        expression_u = parse_math_expression(expression_u_text)
        expression_v = parse_math_expression(expression_v_text)
        expression_w = parse_math_expression(expression_w_text)

        parameter_values = render_parameter_sliders(
            [expression_u, expression_v, expression_w]
        )

        X, Y, Z, U, V, W = evaluate_vector_field_3d(
            expression_u=expression_u,
            expression_v=expression_v,
            expression_w=expression_w,
            x_min=x_min,
            x_max=x_max,
            y_min=y_min,
            y_max=y_max,
            z_min=z_min,
            z_max=z_max,
            points=points,
            parameter_values=parameter_values,
        )

        fig = create_vector_field_3d_plot(
            X=X,
            Y=Y,
            Z=Z,
            U=U,
            V=V,
            W=W,
            title=f"Campo vectorial 3D: F=({expression_u_text}, {expression_v_text}, {expression_w_text})",
        )

        st.plotly_chart(fig, use_container_width=True)
        render_gif_download(fig, "campo_vectorial_3d.gif")

        with st.expander("Información matemática"):
            st.latex("u(x,y,z) = " + str(expression_u))
            st.latex("v(x,y,z) = " + str(expression_v))
            st.latex("w(x,y,z) = " + str(expression_w))
            if parameter_values:
                st.json(parameter_values)

except Exception as error:
    st.error("No se pudo generar la visualización.")
    st.write("Revisa que las expresiones estén escritas correctamente.")
    st.exception(error)