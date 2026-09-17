"""Author registered paperdoll assets; runtime uses only (0, 0) layers.

Source illustrations are subscription image_gen outputs. User authorized
precise scripted image processing by continuing the proposed next step.
No reference-game image is used in this build.
"""
from pathlib import Path
import json, hashlib, argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source',type=Path,default=Path(__file__).resolve().parents[1]/'docs/battle-paperdoll/source')
parser.add_argument('--output',type=Path,required=True,help='Build destination; do not point to live game assets before review.')
args=parser.parse_args()
ROOT=args.source
OUT=args.output
OUT.mkdir(parents=True,exist_ok=True)
SIZE=(1254,1254)
ORIGINAL=ROOT/'original-body.png'

def clean(im):
    a=np.array(im.convert('RGBA'))
    # Remove near-transparent scattered generator residue, keeping edge coverage.
    a[:,:,3]=np.where(a[:,:,3] < 32, 0, a[:,:,3])
    a[a[:,:,3]==0,:3]=0
    return Image.fromarray(a)

def source(name):
    return clean(Image.open(ROOT/(name+'-source.png')))

def polygon_layer(im, points):
    mask=Image.new('L',SIZE)
    ImageDraw.Draw(mask).polygon(points,fill=255)
    mask=mask.filter(ImageFilter.GaussianBlur(0.45))
    a=np.array(im)
    a[:,:,3]=(a[:,:,3].astype(float)*np.asarray(mask)/255).astype('uint8')
    return Image.fromarray(a)

def affine(im,sx,sy,tx,ty):
    return im.transform(SIZE,Image.Transform.AFFINE,(1/sx,0,-tx/sx,0,1/sy,-ty/sy),Image.Resampling.BICUBIC)

def similarity(im,p0,p1,q0,q1):
    p=complex(*p1)-complex(*p0)
    q=complex(*q1)-complex(*q0)
    z=q/p
    t=complex(*q0)-z*complex(*p0)
    inverse=1/z
    off=-t/z
    return im.transform(SIZE,Image.Transform.AFFINE,(inverse.real,-inverse.imag,off.real,inverse.imag,inverse.real,off.imag),Image.Resampling.BICUBIC)

body=source('body')
original=clean(Image.open(ORIGINAL))
left=polygon_layer(original,[(475,485),(479,471),(491,457),(504,454),(516,465),(540,473),(553,486),(569,498),(579,502),(580,510),(570,515),(566,524),(552,532),(542,538),(530,539),(518,532),(508,524),(497,514),(485,515),(476,508)])
right=polygon_layer(original,[(777,496),(787,480),(802,470),(817,471),(835,479),(846,494),(847,522),(839,546),(825,553),(808,551),(793,545),(785,532),(780,518),(776,514)])
leather=affine(source('leather'),0.65,0.60,191,120)
chain_src=source('chain')
# These detached white cuff fragments belong to the body, not the mail overlay.
a=np.array(chain_src)
a[590:720,400:520,3]=0
a[590:730,890:1030,3]=0
chain=affine(Image.fromarray(a),0.65,0.65,190,70)
spear=similarity(source('spear'),(530,598),(811,614),(533,506),(812,515))
sword=similarity(source('sword'),(599,754),(660,702),(811,516),(840,491))

layers={'body':body,'leather':leather,'chain':chain,'hand_left':left,'hand_right':right,'sword':sword,'spear':spear}
for name,im in layers.items():
    im.save(OUT/(name+'.png'))

def compose(armor,weapon):
    im=body.copy()
    if armor: im=Image.alpha_composite(im,layers[armor])
    # Empty off hand below weapon; gripping hands above weapon.
    if weapon=='sword': im=Image.alpha_composite(im,left)
    if weapon: im=Image.alpha_composite(im,layers[weapon])
    if weapon!='sword': im=Image.alpha_composite(im,left)
    im=Image.alpha_composite(im,right)
    return im

preview=Image.new('RGB',(1500,1560),'#38434b')
for row,armor in enumerate((None,'leather','chain')):
    for col,weapon in enumerate((None,'sword','spear')):
        im=compose(armor,weapon)
        im.save(OUT/('preview-%s-%s.png'%(armor or 'cloth',weapon or 'unarmed')))
        thumb=im.resize((500,500),Image.Resampling.LANCZOS)
        preview.paste(thumb,(col*500,row*520+20),thumb)
        ImageDraw.Draw(preview).text((col*500+10,row*520+2),'%s / %s'%(armor or 'cloth',weapon or 'unarmed'),fill='white',font_size=18)
preview.save(OUT/'matrix.png')
detail=Image.new('RGB',(1500,900),'#38434b')
for row,armor in enumerate((None,'leather','chain')):
    for col,weapon in enumerate((None,'sword','spear')):
        crop=compose(armor,weapon).crop((430,400,890,620))
        detail.paste(crop,(col*500,row*300+35),crop)
        ImageDraw.Draw(detail).text((col*500+10,row*300+5),'%s / %s'%(armor or 'cloth',weapon or 'unarmed'),fill='white',font_size=18)
detail.save(OUT/'wrists.png')
manifest={'canvas':SIZE,'source':'subscription image_gen plus authored registration and masks','model_id':'not exposed by provider','layers':{n:{'sha256':hashlib.sha256((OUT/(n+'.png')).read_bytes()).hexdigest(),'bbox':im.getchannel('A').getbbox()} for n,im in layers.items()},'status':'candidate; requires visual and engine review'}
(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print('Built',len(layers),'registered layers and nine candidate composites at',OUT)
