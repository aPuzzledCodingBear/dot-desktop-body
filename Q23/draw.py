"""In Blender, pass folder of untransformed STEP tessellations after --."""
from pathlib import Path
import bpy as b,sys
from mathutils import Vector
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.use_denoising=True
s.render.resolution_x=1200;s.render.resolution_y=1350;s.render.resolution_percentage=100
s.world=b.data.worlds.new('neutral')
s.world.use_nodes=True
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.65,.71,.75,1)
def mat(o,c):
 m=b.data.materials.new('finish')
 m.diffuse_color=tuple((int(c[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
 o.data.materials.append(m)
objs={}
for path in sorted(Path(sys.argv[-1]).glob('*.stl')):
 n=path.stem
 b.ops.wm.stl_import(filepath=str(path.resolve()))
 o=b.context.object;objs[n]=o
 c='f2e6d8'
 for prefix,tone in [('01_Cowl','171e25'),('04_','20252a'),('05_','0c101a'),('Smile','ffefba'),('frame','4b6d85'),('J10','39a694'),('FRONT','ed8239'),('OEM','cd4d30'),('10_Shutter','dc5035'),('K15','e64a32'),('K_','424754'),('J06','3b4452')]:
  if n.startswith(prefix):c=tone
 mat(o,c)
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
for pos,p in [((500,-700,700),4200000),((-400,-300,400),1300000),((100,450,500),3500000)]:
 b.ops.object.light_add(type='AREA',location=pos);o=b.context.object;o.data.energy=p;o.data.size=450;look(o,(0,0,145))
b.ops.object.camera_add()
cam=s.camera=b.context.object;cam.data.type='ORTHO';cam.data.clip_end=4000
for n,pos,z,w in [('assembly',(520,-1200,460),142,600),('linkage',(-450,-1100,620),130,310)]:
 if n=='linkage':
  for tag,o in objs.items():o.hide_render=not tag.startswith(('FRONT','OEM','DECK','J05','J06','J07','J08','K05','K06','K07'))
 cam.location=pos;look(cam,(0,0,z));cam.data.ortho_scale=w
 s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
