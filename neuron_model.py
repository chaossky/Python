#neuron_model.py
import vedo

#vedo.settings.default_backend="k3d"
vedo.settings.default_backend="vtk"
soma=vedo.Sphere(pos=(0,0,0),r=0.7).color("orange")
axon=vedo.Line((0,0,0),(0,0,4)).lw(9).color("cyan")

dendrites=[]
for end in [
    (2,1,1),(-2,1,1),
    (2,-1,1),(-2,-1,1),
    (1,2,0),(-1,-2,0)
]:
    dendrites.append(
        vedo.Line((0,0,0),end).lw(7).color("lime")
    )
    
vedo.show([soma,axon]+dendrites,
          axes=1,title="3D Neuron Structure")
