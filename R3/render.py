"""Run in Blender background after geometry.py from the R3 directory."""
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




for mode in ['whole','drive','arm','test']:
    for name,o in objs.items():
        g=data[name]['group']
        o.matrix_world=M.Identity(4)
        o.hide_render=name.startswith(('CatchPath','ClampZone'))
        if mode=='whole':
            for axis,point,angle in pose(g,-6,53,14,-5,140):
                v=V(point);step=M.Translation(v)
                if axis!='T':step=step@M.Rotation(radians(angle),4,axis)@M.Translation(-v)
                o.matrix_world=step@o.matrix_world
        if mode=='drive':
            o.hide_render=g in ('head','lid','wrist','fork','fixed','basePinion') or name.startswith(('Jack_stand70','Jack_6900_70','L_hood','SideGuard','L_pillar1','Link','Rear','Top','Arm','Brake_post1','Brake_buffer1','Stop','L_stop','L_6001_1','L_liv'))
        if mode=='arm':
            o.hide_render=g in ('head','lid','fork','fixed','basePinion') or name.startswith(('L_hood','SideGuard','CatchPath','Link1_24s1','Link1_68s1'))
        if mode=='test':o.hide_render=True
    if mode=='test':
        for name,x,y,color in [('FrontHalf',-125,-84,'537584'),('RearHalf',-75,-81,'537584'),('HandJig',-22,51,'9db7ba'),('Gear23',-21,-12,'eb7436'),('Gear46',44,-55,'eb7436'),('Clevis16',-23,-79,'ead6b8'),('Clevis20',49,-109,'ead6b8'),('Sleeve16',-14,-106,'f7e8d0'),('Sleeve20',10,-106,'f7e8d0')]:
            b.ops.wm.stl_import(filepath=os.path.abspath('bench/'+name+'.stl'))
            ob=b.context.object
            ob.location=V((x,y,0))
            mat(ob,color)
            b.ops.object.shade_smooth_by_angle(angle=.6)
    target,offset,scale={'whole':((0,0,250),(630,-1180,410),710),'drive':((30,-5,167),(1050,-350,460),258),'arm':((86,-4,222),(900,-410,350),314),'test':((8,-10,10),(0,-340,1020),315)}[mode]
    cam.location=V(target)+V(offset);aim(cam,target)
    cam.data.ortho_scale=scale
    s.render.film_transparent=mode!='whole'
    floor.hide_render=mode!='whole'
    s.render.resolution_x,s.render.resolution_y=(1740,1840) if mode=='whole' else (1330,1070)
    s.render.filepath=os.path.abspath('images/Dot-R3.png' if mode=='whole' else '.scratch/'+mode+'.png')
    b.ops.render.render(write_still=True)
