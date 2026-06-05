import tempfile
from pathlib import Path

import imageio.v2 as imageio


def export_rotating_gif(fig, filename="newton_lab_graph.gif", frames=36, duration=0.08):
    images = []

    with tempfile.TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)

        for i in range(frames):
            angle = 2 * 3.141592653589793 * i / frames

            camera = dict(
                eye=dict(
                    x=1.8 * __import__("math").cos(angle),
                    y=1.8 * __import__("math").sin(angle),
                    z=1.2,
                )
            )

            fig.update_layout(scene_camera=camera)

            image_path = tmpdir_path / f"frame_{i:03d}.png"

            fig.write_image(str(image_path), width=1000, height=800)

            images.append(imageio.imread(image_path))

        gif_path = tmpdir_path / filename
        imageio.mimsave(gif_path, images, duration=duration)

        return gif_path.read_bytes()