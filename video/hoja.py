"""Hoja de contacto de un video: python hoja.py video.mp4 salida.png [n]"""
import subprocess, sys, json, os
from PIL import Image
src, out = sys.argv[1], sys.argv[2]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 8
dur = float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout)
ims=[]
for i in range(n):
    t = dur*(i+0.5)/n
    p = os.path.join(os.path.dirname(os.path.abspath(out)), f"_f{i}.png")
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",src,"-frames:v","1","-vf","scale=640:-1",p])
    ims.append(Image.open(p))
w,h=ims[0].size; cols=4; rows=(n+cols-1)//cols
c=Image.new("RGB",(w*cols,h*rows),"white")
for i,im in enumerate(ims): c.paste(im,((i%cols)*w,(i//cols)*h))
c.save(out); print(f"{dur:.2f}s")
