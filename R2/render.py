"""Run in Blender background after geometry.py from the R2 directory."""
import sys
sys.path.insert(0,'.')
from motion import pose,loom,A,aim as target_angles,Z,Y
import bpy as b, math,json,os
from mathutils import Vector as V, Matrix as M
from math import radians,cos,sin
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES'
s.cycles.samples=14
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
    if n=='Brake_space':col='f0752b'
    bs=mat(o,col,n.startswith('Smile'))
    if p['route'] in ('LPBF','SHAFT') and col not in ['eedfca']:bs.inputs['Metallic'].default_value=.62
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
    mod.width=.35
    mod.segments=3
    mod.harden_normals=True
b.ops.mesh.primitive_plane_add(size=10000,location=(0,0,-.1))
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



palette={'LPBF':'258f9e','BUY':'34455f','SHAFT':'34455f','PLA':'f4d397','TBD':'ff6527'}
for mode in ['hero','layout','detail']:
    if mode=='hero' and 'ONLY_BOARD' in os.environ:continue
    for name,o in objs.items():
        g=data[name]['group']
        o.matrix_world=M.Identity(4)
        if mode=='hero':
            for axis,point,angle in pose(g,-8,53,17,-6,132):
                v=V(point);step=M.Translation(v)
                if axis!='T':step=step@M.Rotation(radians(angle),4,axis)@M.Translation(-v)
                o.matrix_world=step@o.matrix_world
        else:
            o.data.materials.clear()
            mat(o,palette[data[name]['route']])
            if mode=='layout':
                if name=='L_hood':o.hide_render=True
            else:
                o.hide_render=g in ['head','lid','fork','wrist','arm68','fixed','basePinion'] or name.startswith(('L_hood','Link','Top','Rear','Key','L_lug','L_pillar-1','L_6001_-1','Brake_post-1','Brake_buffer-1'))
    target,offset,scale={'hero':((0,0,263),(680,-1120,310),630),'layout':((0,0,267),(-600,-1100,340),620),'detail':((-12,0,166),(-540,940,580),351)}[mode]
    cam.location=V(target)+V(offset);aim(cam,target)
    cam.data.ortho_scale=scale
    s.render.film_transparent=mode!='hero'
    floor.hide_render=mode!='hero'
    s.render.resolution_x,s.render.resolution_y={'hero':(1440,1728),'layout':(980,1530),'detail':(1300,1030)}[mode]
    s.render.filepath=os.path.abspath('images/Dot-R2.png' if mode=='hero' else '.scratch/'+mode+'.png')
    b.ops.render.render(write_still=True)
