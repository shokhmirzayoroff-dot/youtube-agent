# title + drawn inserts for the marathon film, 30 fps -> ent/<frame>.jpg ; end card -> en/end.png.  usage: ins_en.py [all | t1 t2 ...]
import asyncio,json,os,sys
from playwright.async_api import async_playwright
SH={s['id']:s for s in json.load(open('en/shots.json'))['shots']}; LN={(l['sc'],l['k']):l for l in json.load(open('en/time.json'))['lines']}
JS=open('ins_en.js').read()
END='''<meta charset="utf-8"><style>@font-face{font-family:F;font-weight:700;src:url(/fredoka-latin-700-normal.woff2)}body{margin:0}</style><svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080"><g transform="translate(960,150)"><rect x="-690" y="-92" width="1380" height="236" rx="52" fill="#fffdf7" stroke="#241e2e" stroke-width="10"/><text text-anchor="middle" y="-8" font-family="F" font-weight="700" font-size="62" fill="#241e2e">For more weird true stories</text><g transform="translate(0,70)"><rect x="-210" y="-46" width="420" height="96" rx="48" fill="#d8322a" stroke="#241e2e" stroke-width="8"/><text text-anchor="middle" x="0" y="22" font-family="F" font-weight="700" font-size="58" fill="#fff" letter-spacing="2">subscribe</text></g></g></svg>'''
IDS=['TT','Ib','Ic','Id','Iw','Ip','In']
async def main():
    only=[float(x) for x in sys.argv[1:] if x!='all']
    async with async_playwright() as p:
        br=await p.chromium.launch(args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"],executable_path="/opt/pw-browsers/chromium"); pg=await br.new_page(viewport={"width":1920,"height":1080})
        pg.on("pageerror",lambda e:print("ERR",str(e)[:300]))
        await pg.goto("http://localhost:8766/en.html"); await pg.wait_for_function("window.ready===true",timeout=60000); await pg.evaluate(JS); await pg.evaluate("Promise.all([document.fonts.load('700 50px F'),document.fonts.load('600 50px F')])"); await pg.wait_for_timeout(200)
        os.makedirs('ent',exist_ok=True); n=0
        for i in IDS:
            s=SH[i]; f0=int(s['t']*30+.999); f1=int(s['e']*30+.999)
            for f in range(f0,f1):
                if only and not any(abs(f/30-x)<.017 for x in only): continue
                await pg.evaluate("([i,t,T,d])=>INS(i,t,T,d)",[i,f/30-s['t'],f/30,s['e']-s['t']]); await pg.screenshot(path=f'ent/{f}.jpg',type='jpeg',quality=94); n+=1
        open('out/end.html','w').write(END); pg2=await br.new_page(viewport={"width":1920,"height":1080}); await pg2.goto("http://localhost:8766/end.html"); await pg2.evaluate("document.fonts.load('700 50px F')"); await pg2.wait_for_timeout(150); await pg2.screenshot(path='en/end.png',omit_background=True); await br.close(); print(n,'insert frames')
asyncio.run(main())
