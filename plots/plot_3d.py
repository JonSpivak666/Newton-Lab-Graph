import plotly.graph_objects as go


def create_surface_3d_plot(X, Y, Z, expression_text):
    fig = go.Figure()

    fig.add_trace(
        go.Surface(
            x=X,
            y=Y,
            z=Z,
            colorscale="Viridis",
            contours={
                "z": {
                    "show": True,
                    "usecolormap": True,
                    "highlightcolor": "white",
                    "project_z": True,
                }
            },
        )
    )

    fig.update_layout(
        title=f"Superficie 3D: z = {expression_text}",
        template="plotly_dark",
        height=700,
        scene=dict(
            xaxis_title="x",
            yaxis_title="y",
            zaxis_title="z",
        ),
    )

    return fig