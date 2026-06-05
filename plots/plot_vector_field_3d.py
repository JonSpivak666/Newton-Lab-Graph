import plotly.graph_objects as go


def create_vector_field_3d_plot(X, Y, Z, U, V, W, title):
    fig = go.Figure()

    fig.add_trace(
        go.Cone(
            x=X.flatten(),
            y=Y.flatten(),
            z=Z.flatten(),
            u=U.flatten(),
            v=V.flatten(),
            w=W.flatten(),
            sizemode="absolute",
            sizeref=0.35,
            anchor="tail",
            colorscale="Viridis",
            showscale=True,
        )
    )

    fig.update_layout(
        title=title,
        template="plotly_dark",
        height=750,
        scene=dict(
            xaxis_title="x",
            yaxis_title="y",
            zaxis_title="z",
        ),
    )

    return fig