"""Record actual Chromium inputs. The pointer dot is the only overlay."""
import base64
import subprocess
import sys
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1] / 'ui-ux-master/assets'
SHOTS = {
    'camera': (1280,720,10), 'rind': (1280,720,8), 'pinefall': (1280,720,7),
    'print': (1280,720,10), 'sky': (1280,720,6), 'app': (390,844,7),
    'phone': (390,844,7), 'note': (390,844,7), 'duo': (1120,630,6),
    'queue': (1120,630,6), 'post': (800,1000,3), 'chart': (1280,720,3),
}
DOT = """
addEventListener('DOMContentLoaded',()=>{
 const dot=document.createElement('span')
 dot.style.cssText='position:fixed;pointer-events:none;z-index:9999;border-radius:50%;width:18px;height:18px;background:#171927;border:2px solid white;box-shadow:0 2px 6px #0005;left:-50px;top:-50px'
 document.body.append(dot)
 addEventListener('pointermove',e=>{
   const host=document.querySelector('dialog[open]')||document.body
   if(dot.parentNode!==host)host.append(dot)
   dot.style.left=e.clientX-9+'px'
   dot.style.top=e.clientY-9+'px'
 })
 addEventListener('pointerdown',()=>dot.animate([{scale:1.55},{scale:.75},{scale:1}],{duration:270}))
})
"""


def capture(browser, out, name):
    width,height,duration = SHOTS[name]
    page=browser.new_page(viewport=dict(width=width,height=height),device_scale_factor=1.5,offline=True)
    page.set_default_timeout(3200)
    page.add_init_script(DOT)
    src={'phone':'rind','note':'duo'}.get(name,name)
    frames=[]
    session=page.context.new_cdp_session(page)
    def receive(event):
        frames.append((event['metadata']['timestamp'],event['data']))
        session.send('Page.screencastFrameAck',dict(sessionId=event['sessionId']))
    session.on('Page.screencastFrame',receive)
    page.goto((ROOT/f'{src}.html').as_uri())
    page.evaluate('document.fonts.ready')
    session.send('Page.startScreencast',dict(format='jpeg',quality=97,everyNthFrame=1))
    start=time.time()
    def until(second):
        page.wait_for_timeout(max(1,1000*(start+second-time.time())))
    def hit(second,selector):
        until(second-.29)
        el=page.locator(selector).first
        b=el.bounding_box()
        page.mouse.move(b['x']+b['width']/2,b['y']+b['height']/2,steps=12)
        until(second)
        el.click()
    def scroll(second,selector):
        until(second)
        page.locator(selector).evaluate("el=>el.scrollIntoView({behavior:'smooth',block:'center'})")
    if name=='camera':
        hit(1.05,'#moss')
        hit(2.1,'#chalk')
        hit(3,'#ember')
        hit(4,'.action')
        hit(5.5,'[data-stop="11"]')
        hit(6.7,'[data-stop="5.6"]')
        hit(7.7,'[data-stop="2.8"]')
        hit(8.7,'[data-stop="11"]')
    if name=='pinefall':
        hit(1.0,'#night')
        hit(3.2,'#dawn')
        hit(5.4,'#dusk')
    if name=='rind':
        until(.45)
        page.mouse.move(730,342,steps=14)
        page.mouse.down()
        for i in range(25):
            page.mouse.move(730-i*7,342-i*.5)
            page.wait_for_timeout(16)
        page.mouse.up()
        hit(2.8,'#next')
        hit(4.35,'#next')
        scroll(5.25,'.tasting')
        hit(6.7,'.tasting button:nth-of-type(3)')
    if name=='print':
        hit(1,'main button')
        hit(2.15,'main button')
        scroll(3,'.press')
        hit(4.2,'#play')
        hit(5.5,'#play')
        hit(6.25,'#play')
        scroll(8.7,'footer')
    if name=='sky':
        hit(1.9,'#open')
        until(2.5)
        page.keyboard.type('I saved you a seat by the window.',delay=60)
    if name=='phone':
        hit(1.7,'#next')
        hit(4.6,'#next')
    if name=='app':
        scroll(.75,'button')
        hit(2.5,'button')
        hit(5.2,'button')
    if name=='note':
        hit(1,'#back')
        hit(2,'text=Lavender')
        hit(3.1,'textarea')
        page.keyboard.type('First flowers in June.',delay=65)
        hit(5.6,'.action')
    if name=='duo':
        hit(.85,'text=Oxeye daisy')
        hit(2.1,'text=Lavender')
        hit(2.95,'textarea')
        page.keyboard.type('The bees arrived today.',delay=60)
        hit(5.15,'.action')
    if name=='queue':
        hit(.85,'text="In review"')
        hit(2,'[aria-label="Approve After Hours"]')
        hit(3.25,'button:text-is("Approved")')
        hit(4.5,'[aria-label="Undo approval for After Hours"]')
    until(duration+.15)
    session.send('Page.stopScreencast')
    page.close()
    assert len(frames)>1,(name,len(frames))
    print(name,len(frames),'frames',round(frames[0][0]-start,2),round(frames[-1][0]-start,2),flush=True)
    command=['ffmpeg','-loglevel','error','-n','-f','image2pipe','-vcodec','mjpeg','-framerate','30',
             '-i','-','-vf','scale=trunc(iw/2)*2:trunc(ih/2)*2:out_range=tv,setsar=1,format=yuv420p',
             '-c:v','libx264','-preset','veryfast','-crf','12',str(out/f'{name}.mp4')]
    with subprocess.Popen(command,stdin=subprocess.PIPE) as encoder:
        cursor=0
        for n in range(duration*30):
            while cursor+1<len(frames) and frames[cursor+1][0]-start<=n/30:
                cursor+=1
            encoder.stdin.write(base64.b64decode(frames[cursor][1]))
    assert encoder.returncode==0


if __name__=='__main__':
    dest=Path(sys.argv[1])
    dest.mkdir(parents=True,exist_ok=True)
    with sync_playwright() as pw:
        browser=pw.chromium.launch()
        for shot in sys.argv[2:] or SHOTS:
            capture(browser,dest,shot)
        browser.close()
