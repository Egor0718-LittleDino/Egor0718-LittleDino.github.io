import asyncio, json
from playwright.async_api import async_playwright
async def main():
    out={}
    async with async_playwright() as p:
        b=await p.chromium.launch()
        for f in ('ch08','ch09','ch24','ch25'):
            pg=await b.new_page(viewport={'width':1200,'height':900})
            await pg.goto(f'file:///home/claude/site/{f}.html'); await pg.wait_for_timeout(400)
            out.update(await pg.evaluate("""()=>Object.fromEntries([...document.querySelectorAll('.oc[data-k]')]
                .map(c=>{const tx=c.querySelector('.tx');
                   return [c.dataset.k, Math.round(tx ? tx.scrollHeight+18 : c.getBoundingClientRect().height)]}))"""))
        await b.close()
    json.dump(out, open('/home/claude/dgm/spans.json','w'), indent=0)
    big={k:v for k,v in out.items() if v>150}
    print(len(out),'cards measured;', len(big),'take two rows:', big)
asyncio.run(main())
