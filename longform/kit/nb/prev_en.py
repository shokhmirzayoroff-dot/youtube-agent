# usage: prev_en.py K N [shot ids...]  -> half-size previews of shots (worker K of N); 2 moments per shot
import sys,asyncio,base64,json,time
from playwright.async_api import async_playwright
ARGS=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]
async def main():
    K,N=int(sys.argv[1]),int(sys.argv[2]); want=sys.argv[3:]
    async with async_playwright() as p:
        br=await p.chromium.launch(args=ARGS,executable_path="/opt/pw-browsers/chromium"); pg=await br.new_page(viewport={"width":960,"height":540})
        ERR=[]; pg.on("pageerror",lambda e:ERR.append(str(e)[:400])); pg.on("console",lambda m:print("CON",m.text[:200],flush=True) if m.type=="error" and "404" not in m.text else None)
        await pg.goto("http://localhost:8766/en.html"); 
        for _ in range(100):
            if ERR: print("PAGE ERROR",ERR[0]); return
            if await pg.evaluate("window.ready===true"): break
            await pg.wait_for_timeout(200)
        await pg.wait_for_timeout(200)
        S=await pg.evaluate("SHOTS"); L=[s for s in S if s["id"]!="TT" and s["id"][0]!="I" and (not want or s["id"] in want)]
        await pg.evaluate("window.setHalf&&setHalf()")
        for s in L[K::N]:
            for j,u in enumerate((0.3,0.85)):
                t=s["t"]+(s["e"]-s["t"])*u; t0=time.time()
                try: m=json.loads(await pg.evaluate(f"R3({t:.4f})"))
                except Exception as e: print("FAIL",s["id"],str(e)[:300],flush=True); continue
                b=await pg.evaluate("grab(0.85)"); open(f"enp/{s['id']}_{j}.jpg","wb").write(base64.b64decode(b)); json.dump(dict(t=t,**m),open(f"enp/{s['id']}_{j}.json","w"))
            print(s["id"],round(time.time()-t0,2),end=" ",flush=True)
        await br.close()
asyncio.run(main())
