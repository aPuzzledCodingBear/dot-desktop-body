"""Run in Blender background from repository root after build.py."""
import bpy as b, math,json,os
from mathutils import Vector as V, Matrix as M
from math import radians,cos,sin
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=10
s.cycles.use_denoising=True
s.render.resolution_percentage=100
s.render.resolution_x=s.render.resolution_y=1080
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
for n,p in data['parts'].items():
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
def rot(origin,a):
    return M.Translation(origin)@M.Rotation(radians(a),4,'X')@M.Translation(-V(origin))
def view(name,loc,scale,center,angle,flap=0,exp=False):
    cam.location=V(loc)+V(center)
    aim(cam,center)
    cam.data.ortho_scale=scale
    dy=47-data['L']*cos(radians(angle))-data['Y']
    dz=100+data['L']*sin(radians(angle))-data['Z']
    floor.location.z=-117 if exp else -.1
    for n,o in objs.items():
        p=data['parts'][n]
        g=p['group']
        T=M.Identity(4)
        if g in ('head','lid'):T=M.Translation((0,dy,dz))
        if g=='lid':T=T@rot((0,data['Y']-44,data['Z']+data['hz']),-flap)
        if g.startswith('arm'):T=rot((0,int(g[3:]),63),data['low']-angle)
        if exp:T=M.Translation(p['offset'])@T
        o.matrix_world=T
    s.render.filepath=os.path.abspath('images/'+name+'.png')
    b.ops.render.render(write_still=True)
view('closed',(360,-900,210),355,(0,-12,138),40)
view('open',(0,-900,0),340,(0,0,148),40,165)
view('raised',(900,-10,42),388,(0,0,163),76,165)
view('exploded',(650,-740,370),580,(0,-25,90),40,0,True)

