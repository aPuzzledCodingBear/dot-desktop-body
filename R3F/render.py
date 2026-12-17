"""Run in Blender background after geometry.py from the R3F directory."""
import sys
sys.path.insert(0,'.')
from motion import pose,loom,A,aim as target_angles,Z,Y
import bpy as b, math,json,os
from mathutils import Vector as V, Matrix as M
from math import radians,cos,sin
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=6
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
    return bs
colors={'ivory':'eedfca','dark':'414048','glass':'121317','black':'08090c','steel':'a5a09c','amber':'ed6736','pcb':'3a6766','light':'ffe6ae','lens':'485866','blue':'699ba4'}
objs={}
for n,p in data.items():
    b.ops.wm.stl_import(filepath=os.path.abspath(p['file']))
    o=b.context.object
    o.name=n
    objs[n]=o
    col=colors[p['color']]
    if n.startswith(('Link','L_pillar','Brake_post')):col='707981'
    if n.startswith('Y_trim'):col='bd6b41'
    if n.startswith('ForkCap'):col='c9a47e'
    if n.startswith('CatchPath'):o.hide_render=True
    if n=='Board':col='c49f78'
    if n.startswith('Gear'):col='f28238'
    bs=mat(o,col,n.startswith('Smile'))
    if p['color']=='steel' and col not in ['eedfca']:bs.inputs['Metallic'].default_value=.62
    if col=='eedfca':
        nodes=o.data.materials[0].node_tree
        bump=nodes.nodes.new('ShaderNodeBump')
        tex=nodes.nodes.new('ShaderNodeTexNoise')
        tex.inputs['Scale'].default_value=480
        bump.inputs['Strength'].default_value=.09
        bump.inputs['Distance'].default_value=.065
        nodes.links.new(tex.outputs['Fac'],bump.inputs['Height'])
        nodes.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
    b.ops.object.shade_smooth_by_angle(angle=.65)
    mod=o.modifiers.new('Soft edge','BEVEL')
    mod.width=.0 if n.startswith(('Gear23','Gear46')) else .35
    mod.segments=3
    mod.harden_normals=True
b.ops.mesh.primitive_plane_add(size=10000,location=(0,0,-18.1))
floor=b.context.object
mat(floor,'b1b8bc')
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





s.render.resolution_x=1440
s.render.resolution_y=1680
s.cycles.samples=20
cam.data.ortho_scale=613
target=V((0,0,252))
for part,o in objs.items():
    o.hide_render=part.startswith(('Board','ClampZone'))
floor.location.z=0
b.ops.mesh.primitive_plane_add(size=9000,location=(0,620,200),rotation=(1.5707963,0,0))
mat(b.context.object,"c6cfd0")
for name,pos in [('front',(0,-1400,0)),('quarter',(770,-1250,315))]:
    cam.location=target+V(pos)
    aim(cam,target)
    s.render.filepath=os.path.abspath('images/R3F-'+name+'.png')
    b.ops.render.render(write_still=True)
