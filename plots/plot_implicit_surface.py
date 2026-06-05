import plotly.graph_objects as go


def create_implicit_surface_plot(X, Y, Z, F, expression_text, level=0.0):
    fig = go.Figure()

    fig.add_trace(
        go.Isosurface(
            x=X.flatten(),
            y=Y.flatten(),
            z=Z.flatten(),
            value=F.flatten(),
            isomin=level,
            isomax=level,
            surface_count=1,
            colorscale="Viridis",
            caps=dict(x_show=False, y_show=False, z_show=False),
            showscale=True,
        )
    )

    fig.update_layout(
        title=f"Superficie implícita: {expression_text} = {level}",
        template="plotly_dark",
        height=750,
        scene=dict(
            xaxis_title="x",
            yaxis_title="y",
            zaxis_title="z",
        ),
    )

    return fig