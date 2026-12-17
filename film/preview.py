"""Make a silent 15-second README loop from real browser shots."""
from pathlib import Path
import subprocess
import sys

root=Path(sys.argv[1])
frames=root/'preview'
frames.mkdir()
for index,(name,start) in enumerate([('camera',3.65),('rind',.1),('print',3.6)]):
    subprocess.run(['ffmpeg','-loglevel','error','-n','-ss',str(start),'-i',str(root/'shots'/f'{name}.mp4'),
                    '-vf','fps=12,scale=864:486:flags=lanczos','-frames:v','60',str(frames/f'{index}-%03d.png')],check=True)
paths=sorted(frames.glob('*.png'))
assert len(paths)==180
args=['img2webp','-quiet','-loop','0','-o',str(root/'preview.webp'),'-lossy','-q','80','-m','4']
for i,path in enumerate(paths):
    args.extend(['-d',str([83,83,84][i%3]),str(path)])
subprocess.run(args,check=True)
