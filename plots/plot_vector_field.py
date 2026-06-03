import plotly.graph_objects as go


def create_vector_field_plot(X, Y, U, V, title):
    fig = go.Figure()

    arrow_scale = 0.35

    for i in range(X.shape[0]):
        for j in range(X.shape[1]):
            x0 = X[i, j]
            y0 = Y[i, j]
            x1 = x0 + arrow_scale * U[i, j]
            y1 = y0 + arrow_scale * V[i, j]

            fig.add_trace(
                go.Scatter(
                    x=[x0, x1],
                    y=[y0, y1],
                    mode="lines",
                    line=dict(width=2),
                    showlegend=False,
                    hoverinfo="skip",
                )
            )

            fig.add_trace(
                go.Scatter(
                    x=[x1],
                    y=[y1],
                    mode="markers",
                    marker=dict(size=4),
                    showlegend=False,
                    hoverinfo="skip",
                )
            )

    fig.update_layout(
        title=title,
        template="plotly_dark",
        height=700,
        xaxis_title="x",
        yaxis_title="y",
        showlegend=False,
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