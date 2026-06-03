import plotly.graph_objects as go


def create_parametric_2d_plot(t_values, x_values, y_values, x_expression_text, y_expression_text):
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=x_values,
            y=y_values,
            mode="lines",
            name="Curva paramétrica",
            line=dict(width=3),
            customdata=t_values,
            hovertemplate="t=%{customdata:.4f}<br>x=%{x:.4f}<br>y=%{y:.4f}<extra></extra>",
        )
    )

    fig.update_layout(
        title=f"Curva paramétrica: x(t)={x_expression_text}, y(t)={y_expression_text}",
        xaxis_title="x(t)",
        yaxis_title="y(t)",
        template="plotly_dark",
        height=700,
        showlegend=True,
    )

    fig.update_xaxes(
        showgrid=True,
        zeroline=True,
        zerolinewidth=2,
        scaleanchor="y",
        scaleratio=1,
    )

    fig.update_yaxes(
        showgrid=True,
        zeroline=True,
        zerolinewidth=2,
    )

    return fig