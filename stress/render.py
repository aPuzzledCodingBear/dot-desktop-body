"""Run in Blender background after geometry.py from the stress directory."""
import sys
sys.path.insert(0,'.')
from motion import pose,loom,A,aim as target_angles,Z,Y
import bpy as b, math,json,os
from mathutils import Vector as V, Matrix as M
from math import radians,cos,sin
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=8
s.cycles.use_denoising=True
s.render.resolution_percentage=100
s.render.resolution_x=s.render.resolution_y=800
s.world=b.data.worlds.new('Studio')
s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.65,.62,.60,1)
s.world.node_tree.nodes['Background'].inputs[1].default_value=.48
s.view_settings.view_transform='AgX'
s.view_settings.look='AgX - Medium High Contrast'
data=json.load(open('.scratch/scene.json'))
def mat(o,col,lit=False):
    m=b.data.materials.new(col)
    m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF')
    rgb=tuple((int(col[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
    bs.inputs['Base Color'].default_value=rgb
    bs.inputs['Roughness'].default_value=.32 if col=='121317' else .48
    if lit:
        bs.inputs['Emission Color'].default_value=rgb
        bs.inputs['Emission Strength'].default_value=3
    o.data.materials.append(m)
colors={'ivory':'eedfca','dark':'414048','glass':'121317','black':'08090c','steel':'a5a09c','amber':'ed6736','pcb':'3a6766','light':'ffe6ae','lens':'485866','blue':'699ba4'}
objs={}
for n,p in data.items():
    b.ops.wm.stl_import(filepath=os.path.abspath(p['file']))
    o=b.context.object
    o.name=n
    objs[n]=o
    mat(o,colors[p['color']],n.startswith('Smile'))
    b.ops.object.shade_smooth_by_angle(angle=.65)
    mod=o.modifiers.new('Soft edge','BEVEL')
    mod.width=.35
    mod.segments=3
    mod.harden_normals=True
b.ops.mesh.primitive_plane_add(size=10000,location=(0,0,-.1))
floor=b.context.object
mat(floor,'b8aaa2')
def aim(o,target):o.rotation_euler=(V(target)-o.location).to_track_quat('-Z','Y').to_euler()
for loc,pow,size in [((-320,-360,550),3200000,380),((140,200,480),4100000,280),((450,-150,220),1400000,400)]:
    b.ops.object.light_add(type='AREA',location=loc)
    a=b.context.object
    a.data.energy=pow
    a.data.shape='DISK'
    a.data.size=size
    aim(a,(0,0,170))
b.ops.object.camera_add()
cam=s.camera=b.context.object
cam.data.type='ORTHO'
cam.data.clip_end=5000


for mode in ['assembly','drive','brake','catch']:
    top=mode=='assembly'
    for name,o in objs.items():
        g=data[name]['group']
        o.hide_render=not top and (name=='L_hood' or g in ('head','lid','fork') or (mode=='drive' and g in ('arm24','arm68') and name.startswith(('Link','Key','L_lug'))) or (mode=='brake' and g in ('arm24','arm68') and name.startswith(('Link','Key','L_lug'))))
        if mode=='catch':
            for axis,point,angle in pose(g,0,43,0,0,0):
                v=V(point);step=M.Translation(v)
                if axis!='T':step=step@M.Rotation(radians(angle),4,axis)@M.Translation(-v)
                o.matrix_world=step@o.matrix_world
    target={'assembly':(0,0,285),'drive':(0,-10,165),'brake':(0,15,162),'catch':(88,-42,233)}[mode]
    offset={'assembly':(460,-1000,240),'drive':(330,-850,770),'brake':(-310,780,410),'catch':(650,-790,120)}[mode]
    cam.location=V(target)+V(offset);aim(cam,target)
    cam.data.ortho_scale={'assembly':640,'drive':305,'brake':275,'catch':112}[mode]
    s.render.filepath=os.path.abspath('images/'+mode+'.png')
    b.ops.render.render(write_still=True)

