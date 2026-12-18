import pyvista as pv

sphere=pv.Icosphere(nsub=3,radius=1.5)
plotter=pv.Plotter()
plotter.set_background("#071426")

plotter.add_mesh(
    sphere,color="cyan",
    style="wireframe",line_width=1
)
plotter.add_mesh(sphere,color="blue",
                 opacity=0.15)
plotter.show()