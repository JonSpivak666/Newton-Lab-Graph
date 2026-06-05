import plotly.graph_objects as go


def create_contour_plot(X, Y, Z, expression_text):
    fig = go.Figure()

    fig.add_trace(
        go.Contour(
            x=X[0],
            y=Y[:, 0],
            z=Z,
            colorscale="Viridis",
            contours=dict(
                coloring="heatmap",
                showlabels=True,
            ),
            colorbar=dict(title="f(x,y)"),
        )
    )

    fig.update_layout(
        title=f"Curvas de nivel: f(x,y) = {expression_text}",
        template="plotly_dark",
        height=700,
        xaxis_title="x",
        yaxis_title="y",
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