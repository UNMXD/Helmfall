from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/opt/pw-browsers/chromium-1243/chrome-linux64/chrome")
    pg=b.new_page();e=[];pg.on("pageerror",lambda x:e.append(str(x)));pg.on("console",lambda m: e.append(m.text) if m.type=="error" and "favicon" not in m.text and "404" not in m.text else None)
    pg.goto("http://localhost:8766/index.html");pg.wait_for_timeout(800)
    print(e[:5])
