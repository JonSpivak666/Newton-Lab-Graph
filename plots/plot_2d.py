import plotly.graph_objects as go


def create_2d_plot(x_values, y_values, expression_text):
    fig = go.Figure()

    fig.add_trace(
        go.Scatter(
            x=x_values,
            y=y_values,
            mode="lines",
            name=f"f(x) = {expression_text}",
            line=dict(width=3),
        )
    )

    fig.update_layout(
        title=f"Gráfica de f(x) = {expression_text}",
        xaxis_title="x",
        yaxis_title="f(x)",
        template="plotly_dark",
        hovermode="x unified",
        height=650,
    )

    fig.update_xaxes(
        showgrid=True,
        zeroline=True,
        zerolinewidth=2,
    )

    fig.update_yaxes(
        showgrid=True,
        zeroline=True,
        zerolinewidth=2,
    )

    return fig