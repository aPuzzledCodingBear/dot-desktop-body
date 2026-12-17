"""Run in Blender background after geometry.py from the R3E directory."""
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
    if n.startswith('SideGuard'):col='96bbc2'
    if n.startswith('Gear'):col='f28238'
    bs=mat(o,col,n.startswith('Smile'))
    if p['color']=='steel' and col not in ['eedfca']:bs.inputs['Metallic'].default_value=.62
    if n.startswith('SideGuard'):
        bs.inputs['Transmission Weight'].default_value=.86
        bs.inputs['Roughness'].default_value=.12
        bs.inputs['IOR'].default_value=1.47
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





from bpy_extras.object_utils import world_to_camera_view
from motion import center
s.render.film_transparent=True
floor.hide_render=True
s.render.resolution_x=900
s.render.resolution_y=870
target=(0,0,246)
cam.location=V(target)+V((690,-1220,350))
aim(cam,target)
cam.data.ortho_scale=640
b.context.view_layer.update()
def project(p):
    u,v,_=world_to_camera_view(s,cam,V(p))
    return [round(900*u),round(870*(1-v))]
view={}
for name,base,lift,pan,pitch in [('ref',0,58,0,0),('low',0,43,0,0),('high',0,73,0,0),('base',-30,58,0,0),('head',0,58,30,0),('pitch',0,58,0,-17)]:
    for part,o in objs.items():
        o.hide_render=part.startswith(('ClampZone','Board'))
        o.matrix_world=M.Identity(4)
        for axis,point,angle in pose(data[part]['group'],base,lift,pan,pitch,0):
            v=V(point);step=M.Translation(v)
            if axis!='T':step=step@M.Rotation(radians(angle),4,axis)@M.Translation(-v)
            o.matrix_world=step@o.matrix_world
    y,z=center(lift)
    co,si=cos(radians(base)),sin(radians(base))
    c,d=cos(radians(base+pan)),sin(radians(base+pan))
    pitchCentre=V((-y*si,y*co,z))
    axes=[((0,0,0),(0,0,206)),((-169*co-24*si,-169*si+24*co,171),(169*co-24*si,169*si+24*co,171)),(pitchCentre-V((0,0,155)),pitchCentre+V((0,0,120))),(pitchCentre-V((148*c,148*d,0)),pitchCentre+V((148*c,148*d,0)))]
    view[name]=dict(axes=[[project(v) for v in pair] for pair in axes],centre=project(pitchCentre),angles=[base,lift,pan,pitch])
    s.render.filepath=os.path.abspath('.scratch/'+name+'.png')
    b.ops.render.render(write_still=True)
json.dump(view,open('.scratch/axes.json','w'))
