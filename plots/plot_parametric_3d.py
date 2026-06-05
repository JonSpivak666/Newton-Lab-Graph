import plotly.graph_objects as go


def create_parametric_3d_plot(
    t_values,
    x_values,
    y_values,
    z_values,
    x_text,
    y_text,
    z_text,
):
    fig = go.Figure()

    fig.add_trace(
        go.Scatter3d(
            x=x_values,
            y=y_values,
            z=z_values,
            mode="lines",
            line=dict(width=6),
            name="Curva paramétrica 3D",
            customdata=t_values,
            hovertemplate="t=%{customdata:.4f}<br>x=%{x:.4f}<br>y=%{y:.4f}<br>z=%{z:.4f}<extra></extra>",
        )
    )

    fig.update_layout(
        title=f"Curva paramétrica 3D: x(t)={x_text}, y(t)={y_text}, z(t)={z_text}",
        template="plotly_dark",
        height=750,
        scene=dict(
            xaxis_title="x(t)",
            yaxis_title="y(t)",
            zaxis_title="z(t)",
        ),
    )

    return fig