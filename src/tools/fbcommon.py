L=json.load(open('/home/claude/site/library.json'))['paintings'];N=json.load(open('/home/claude/site/notes.json'))
ids=[r['id'] for r in L if r['id'] in N][:16]
G={"title":"Feedback test","style":"ng","hang":"classic","forN":"Angie","fromN":"","rooms":[{"name":"First room","c":0,"items":ids[:8]},{"name":"Second room","c":7,"items":ids[8:16]}]}
async def openwalk(p,G,vp=(1280,800)):
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
    errs=[]
    pg=await b.new_page(viewport={"width":vp[0],"height":vp[1]})
    await pg.route("**/three.min.js",lambda r:r.fulfill(path="/tmp/t3/package/build/three.min.js"));await pg.route("**/RectAreaLightUniformsLib.js",lambda r:r.fulfill(path="/tmp/t3/package/examples/js/lights/RectAreaLightUniformsLib.js"));await pg.route("**/RoomEnvironment.js",lambda r:r.fulfill(path="/tmp/t3/package/examples/js/environments/RoomEnvironment.js"));await pg.route("https://fonts.googleapis.com/**",lambda r:r.abort());await pg.route("https://commons.wikimedia.org/**",lambda r:r.abort())
    pg.on("pageerror",lambda e: errs.append("PAGEERR "+str(e)))
    await pg.goto("http://localhost:8766/test.html");await pg.evaluate("g=>localStorage.setItem('gm-draft',JSON.stringify(g))",G);await pg.reload();await pg.wait_for_timeout(3000)
    await pg.click("#walkBtn");await pg.wait_for_timeout(2500);await pg.click("#wEnter");await pg.wait_for_timeout(4000)
    return pg,b,errs
