"""Cut the recorded pages and the HyperFrames reel to the original score."""
from pathlib import Path
import subprocess
import sys

folder = Path(sys.argv[1])
sources = ['titles','camera','rind','pinefall','print','sky','app','phone','note','duo','queue','post','chart']
args = ['ffmpeg','-n','-loglevel','error']
for name in sources:
    args.extend(['-i',str(folder / ('shots' if name!='titles' else '') / (name+'.mp4'))])
args.extend(['-i',str(folder/'score.wav')])
filters = []
sequence = []
for i in [1,2,3,4,5,9,10,11,12]:
    filters.append(f'[{i}:v]scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,'
                   f'pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=0x172040,setsar=1,format=yuv420p[v{i}]')
for key,start,end in [('open',0,4),('break',4,6),('audit',6,10),('close',10,14)]:
    filters.append(f'[0:v]trim=start={start}:end={end},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[{key}]')
for i in (6,7,8):
    filters.append(f'[{i}:v]scale=444:962:flags=lanczos,setsar=1,pad=536:1080:46:59:color=0x172040[m{i}]')
filters.append('[m6][m7][m8]hstack=inputs=3,pad=1920:1080:156:0:color=0x172040[phones]')
filters.append('[open][v1][v2][v3][v4][v5][break][phones][v9][v10][v11][v12][audit][close]'
               'concat=n=14:v=1:a=0[film]')
subprocess.run(args+['-filter_complex',';'.join(filters),'-map','[film]','-map','13:a',
    '-c:v','libx264','-preset','fast','-crf','16','-pix_fmt','yuv420p','-r','30',
    '-c:a','aac','-b:a','224k','-movflags','+faststart',str(folder/'UI-UX-Master.mp4')],check=True)
