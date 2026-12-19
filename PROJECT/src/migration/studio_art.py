"""Recreate the neutral, unbranded teaching still life. Blender 4.3, Cycles CPU."""
import bpy, math, sys
from pathlib import Path
from mathutils import Vector
from math import sin,cos,pi
target=Path(sys.argv[sys.argv.index('--')+1])
target.mkdir(exist_ok=True,parents=True)
def shade(name,color,rough=.48,metal=0,grain=0):
    m=bpy.data.materials.new(name);m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    if grain:
        noise=m.node_tree.nodes.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=145;noise.inputs['Detail'].default_value=2
        bump=m.node_tree.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.15;bump.inputs['Distance'].default_value=grain
        m.node_tree.links.new(noise.outputs['Fac'],bump.inputs['Height']);m.node_tree.links.new(bump.outputs['Normal'],p.inputs['Normal'])
    return m
def finish(o,mat,b=.035):
    o.data.materials.append(mat)
    if b:
        bevel=o.modifiers.new('Soft edge','BEVEL');bevel.width=b;bevel.segments=4
        o.modifiers.new('Face normals','WEIGHTED_NORMAL')
    return o
def box(name,loc,dim,mat,b=.025):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return finish(o,mat,b)
def arch(x,y,z,R,r,h,t,mat):
    pts=[(-R,0),(-R,h)]+[(R*cos(pi-k*pi/60),h+R*sin(pi-k*pi/60)) for k in range(1,61)]+[(R,0),(r,0),(r,h)]+[(r*cos(k*pi/60),h+r*sin(k*pi/60)) for k in range(1,61)]+[(-r,0)]
    n=len(pts);v=[(x+a,y+d,z+b) for d in [-t/2,t/2] for a,b in pts]
    faces=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,i+n) for i in range(n)]
    m=bpy.data.meshes.new('Arch mesh');m.from_pydata(v,[],faces);m.update()
    o=bpy.data.objects.new('Glazed ceramic arch',m);bpy.context.collection.objects.link(o);finish(o,mat,.048)
def aim(obj,at):obj.rotation_euler=(Vector(at)-obj.location).to_track_quat('-Z','Y').to_euler()
def light(name,pos,power,color,size,at):
    bpy.ops.object.light_add(type='AREA',location=pos);o=bpy.context.object;o.name=name;o.data.energy=power;o.data.color=color;o.data.shape='DISK';o.data.size=size;aim(o,at);return o
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=False
s.render.threads_mode='FIXED';s.render.threads=3
s.world.use_nodes=True;w=s.world.node_tree.nodes.get('Background');w.inputs[0].default_value=(.73,.65,.60,1);w.inputs[1].default_value=.30
paper=shade('Limestone',(.68,.51,.36),.7,grain=.012)
clay=shade('Oxblood ceramic',(.23,.025,.049),.31,grain=.004)
gold=shade('Brushed brass',(.57,.32,.115),.28,.72,grain=.002)
bone=shade('Pale slip',(.81,.69,.54),.55,grain=.011)
rose=shade('Burnished terracotta',(.46,.195,.12),.5,grain=.009)
ground=box('Warm paper sweep',(0,0,-.12),(200,200,.2),paper)
box('Foot of study',(-.48,.1,.26),(3.15,2.05,.56),bone,.06)
box('Second level',(-.83,.35,.72),(2.44,1.45,.37),bone,.04)
arch(-.82,.37,.905,1.04,.52,1.06,.51,clay)
bpy.ops.mesh.primitive_uv_sphere_add(segments=80,ring_count=48,radius=.49,location=(.21,-.49,1.035))
sphere=bpy.context.object;sphere.name='Brass sphere';finish(sphere,gold,0)
for f in sphere.data.polygons:f.use_smooth=True
for i in range(3):
    box('Terracotta sample '+str(i),(1.12,.88,.05+i*.097),(1.02,.85,.085),rose,.023).rotation_euler[2]=-.17+i*.04
key=light('Key',(-4,-4.5,6.9),730,(1,.84,.67),2.35,(0,0,1))
fill=light('Bounce',(2.2,-2.4,3.2),150,(1,.93,.87),4.4,(0,0,1))
rim=light('Rim',(1.5,3.5,5),330,(1,.85,.69),2.4,(-.5,0,1.4))
bpy.ops.object.camera_add();cam=bpy.context.object;s.camera=cam;cam.data.type='ORTHO'
s.render.image_settings.file_format='PNG';s.view_settings.view_transform='AgX'
def take(name,pos,look,scale,size):
    cam.location=pos;aim(cam,look);cam.data.ortho_scale=scale;s.render.resolution_x,s.render.resolution_y=size;s.render.resolution_percentage=100
    s.render.filepath=str((target/(name+'.png')).resolve());bpy.ops.render.render(write_still=True)
take('composition',(4.8,-9.4,5.4),(-.37,.03,1.48),4.95,(650,780))
key.location=(3.2,.8,5.4);aim(key,(-.5,0,1.4));key.data.size=1.15;fill.data.energy=93
take('light',(4.8,-9.4,5.4),(-.37,.03,1.48),4.95,(650,780))
take('detail',(2.2,-6.2,3.7),(-.02,-.26,1.1),2.16,(600,500))
