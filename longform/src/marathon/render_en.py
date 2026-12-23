# render_en.py K [chunk ids]: takes free chunks (4 s each) until none is left; every frame -> enf/<key>.jpg + index line
import sys,asyncio,base64,json,os,time
from playwright.async_api import async_playwright
ARGS=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]
LIM=float(sys.argv[2]) if len(sys.argv)>2 else 1e9
async def main():
    T0=time.time(); os.makedirs('enf',exist_ok=True); os.makedirs('eni',exist_ok=True)
    async with async_playwright() as p:
        br=await p.chromium.launch(args=ARGS,executable_path="/opt/pw-browsers/chromium"); pg=await br.new_page(viewport={"width":960,"height":540})
        ERR=[]; pg.on("pageerror",lambda e:ERR.append(str(e)[:300]))
        await pg.goto("http://localhost:8766/en.html")
        for _ in range(200):
            if ERR: print(ERR[0]); return
            if await pg.evaluate("window.ready===true"): break
            await pg.wait_for_timeout(200)
        await pg.wait_for_timeout(300); S=await pg.evaluate("SHOTS"); TOT=await pg.evaluate("AFT.TOTAL"); n=int(TOT*30)
        C=120; chunks=list(range(0,n,C)); order=[c for r in range(4) for c in chunks[r::4]]
        for c in order:
            if time.time()-T0>LIM: break
            if os.path.exists(f'eni/{c}.json'): continue
            try: os.mkdir(f'eni/{c}.lock')
            except FileExistsError: continue
            out=[]; t1=time.time(); nr=0
            for f in range(c,min(n,c+C)):
                t=f/30; s=[x for x in S if t>=x["t"]-1e-4][-1]
                if not s["live"] and f%2 and out and out[-1]["s"]==S.index(s): out.append(dict(out[-1],f=f)); continue
                m=json.loads(await pg.evaluate(f"R3({t:.5f})"))
                if m["k"]!="TT" and m["k"][0:2]!="IN" and not os.path.exists(f'enf/{m["k"]}.jpg'):
                    b=await pg.evaluate("grab(0.94)"); open(f'enf/{m["k"]}.tmp{sys.argv[1]}','wb').write(base64.b64decode(b)); os.replace(f'enf/{m["k"]}.tmp{sys.argv[1]}',f'enf/{m["k"]}.jpg'); nr+=1
                out.append(dict(m,f=f))
            json.dump(out,open(f'eni/{c}.json','w')); os.rmdir(f'eni/{c}.lock'); print(c,nr,round(time.time()-t1,1),flush=True)
            if ERR: print("ERR",ERR[-1]); 
        await br.close()
asyncio.run(main())
