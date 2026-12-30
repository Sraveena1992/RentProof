"""Deterministic validation on new synthetic layouts. No uploads or network."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as engine:
    browser = engine.chromium.launch(executable_path=os.getenv('CHROME_BIN') or None)
    tab = browser.new_page()
    tab.set_content(Path("index.html").read_text())
    tab.context.set_offline(True)
    results = tab.evaluate("""() => {
        const shifts = [[-16,16],[16,-16],[-7,5],[0,0],[12,9],[-2,-11]]
        let correct = 0, changed = 0, falsePixels = 0, skipped = 0
        for (let seed = 1; seed <= 5; seed++) {
            let state = seed
            const rand = n => (state = (Math.imul(1664525,state)+1013904223)>>>0)%n
            const a = surface(), g = a.getContext('2d')
            g.fillStyle = '#999999'
            g.fillRect(0,0,W,H)
            for(let i=0;i<75;i++){
                const gray = 38+rand(178)
                g.fillStyle = 'rgb('+[gray,gray,gray].join(',')+')'
                g.fillRect(rand(W),rand(H),20+rand(140),20+rand(140))
            }
            for(const [dx,dy] of shifts){
                let b=surface(), h=b.getContext('2d')
                h.drawImage(a,dx,dy)
                let v=h.getImageData(0,0,W,H)
                for(let j=0;j<v.data.length;j+=4){
                    const brightness=(seed-3)*10+rand(7)-3
                    for(let k=0;k<3;k++) v.data[j+k]+=brightness
                }
                h.putImageData(v,0,0)
                if(seed%2) {h.fillStyle='red';h.fillRect(360+dx,210+dy,10,10)}
                const [x,y,m,error]=align(a,b)
                if(error>17){skipped++;continue}
                if(x===-dx && y===-dy)correct++
                const s=surface(), out=s.getContext('2d')
                out.drawImage(b,x,y)
                const left=g.getImageData(0,0,W,H).data,right=out.getImageData(0,0,W,H).data
                offset=m
                for(let j=20;j<430;j++)for(let i=20;i<780;i++){
                    if(!changedAt(left,right,4*(j*W+i)))continue
                    if(seed%2 && i>=360 && i<370 && j>=210 && j<220)changed++
                    else falsePixels++
                }
            }
        }
        function changedAt(a,b,i){return window.changed(a,b,i)}
        return {correct,changed,falsePixels,skipped}
    }""")
    print("30 new generated pairs", results)
    assert results == dict(correct=30,changed=1800,falsePixels=0,skipped=0)
    browser.close()
    # Financial oracle uses Python integers, independent of JavaScript formatting.
    import random, re
    rng = random.Random(421)
    cases = [[rng.randrange(100001) for _ in range(5)] for _ in range(100)]
    cases.extend([[0,0,0,0,0],[500,500,500,500,0],[1000000000,0,0,0,1000000000]])
    browser = engine.chromium.launch(executable_path=os.getenv('CHROME_BIN') or None)
    tab = browser.new_page()
    tab.set_content(Path("index.html").read_text())
    tab.context.set_offline(True)
    outputs=tab.evaluate("""cases=>cases.map(([deposit,x,y,z,offer])=>{
        $('deposit').value=deposit
        $('offer').value=offer
        rows.forEach((r,i)=>r[1].value=[x,y,z][i])
        if(!calc())throw Error('Rejected valid input')
        return ['net','best','risk','reconcile'].map(id=>$(id).textContent)
    })""",cases)
    def number(label):
        return int(re.sub('[^0-9-]','',label) or '0')
    for (d,x,y,z,o),(net,best,risk,msg) in zip(cases,outputs,strict=True):
        balance=d-x-y-z
        assert (number(net),number(best),number(risk))==(balance,d-z,x)
        assert number(msg)==abs(balance-o)
        assert ('below' if o<balance else 'above' if o>balance else 'matches') in msg
    print('103 offline financial checks passed, seed 421')
    browser.close()
