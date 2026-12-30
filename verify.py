from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME_BIN') or ('/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None),args=['--no-sandbox'])
 t=b.new_page(viewport={'width':390,'height':850})
 errors=[]
 t.set_default_timeout(4000)
 t.on('pageerror',lambda e:errors.append(str(e)))
 t.set_content(Path('index.html').read_text())
 assert t.evaluate('document.documentElement.scrollWidth<=390')
 t.context.set_offline(True)
 assert '₹2,500 below' in t.inner_text('#reconcile')
 t.fill('#offer','47500')
 assert 'matches' in t.inner_text('#reconcile')
 t.fill('#offer','48000')
 assert '₹500 above' in t.inner_text('#reconcile')
 t.click('#add')
 t.locator('#ledger .line input').nth(6).fill(' DEEP   cleaning ')
 t.locator('#ledger .line input').nth(7).fill('3200')
 assert 'lines 2 and 4' in t.inner_text('#repeats')
 t.locator('#ledger button').last.click()
 assert t.inner_text('#repeats')==''
 t.click('#show')
 print(t.inner_text('#result'))
 assert int(t.inner_text('#result').split()[0])>0
 img=t.locator('#view').screenshot()
 for field in ['first','last']:
  t.set_input_files('#'+field,dict(name='test.png',mimeType='image/png',buffer=img))
 t.wait_for_function('pics.every(Boolean)')
 t.click('#show')
 assert t.inner_text('#result').startswith('0 of')
 t.evaluate('window.print=()=>window.printed=true')
 t.click('#print')
 t.wait_for_function('window.printed')
 assert t.locator('#paper img').count()==3
 assert len(t.pdf())>5000
 t.on('dialog',lambda d:d.accept())
 t.click('#demo')
 assert not t.locator('#paper img').count()
 assert not errors,errors
 print('mobile layout, change, identity, report, PDF, reset passed')
 assert t.inner_text('#net')=='₹47,500'
 t.click('#auto')
 print(t.inner_text('#diag'),t.inner_text('#result'))
 t.locator('#ledger select').first.select_option(label='Accept')
 assert t.inner_text('#best')=='₹50,700'
 t.fill('#deposit','-10')
 assert t.inner_text('#net')=='—'
 t.fill('#deposit','60000')
 data=t.evaluate("""()=>{
 let records=[]
 for(let i=0;i<24;i++){
 let a=scene(false),b=surface(),g=b.getContext('2d'),x=i%9-4,y=i%7-3,L=i%4*10
 g.drawImage(a,x,y)
 let v=g.getImageData(0,0,W,H)
 for(let j=0;j<v.data.length;j+=4)for(let k=0;k<3;k++)v.data[j+k]+=L
 g.putImageData(v,0,0)
 if(i%2){g.fillStyle='black';g.fillRect(560+x,80+y,10,10)}
 let [u,w,m]=align(a,b)
 let A=a.getContext('2d').getImageData(0,0,W,H).data,B=g.getImageData(0,0,W,H).data
 let before=0,after=0,tp=0
 for(let r=20;r<430;r++)for(let col=20;col<780;col++){
 let p=4*(r*W+col),q=p-4*(u+w*W)
 let diff=(j,o)=>[0,1,2].some(k=>Math.abs(A[p+k]-B[j+k]+o)>42)
 let mark=i%2&&r>=80&&r<90&&col>=560&&col<570
 if(!mark&&diff(p,0))before++
 if(diff(q,m)){if(mark)tp++;else after++}
 }
 records.push([x,y,L,i%2,u,w,before,after,tp])
 }
 return records
 }""")
 print('correct shifts',sum(x==-u and y==-w for x,y,l,k,u,w,*_ in data),'totals',list(map(sum,zip(*data)))[-3:])
 assert all(x==-u and y==-w for x,y,l,k,u,w,*_ in data)
 assert sum(row[-1] for row in data)==1200
 assert sum(row[-2] for row in data)==0
 t.click('#start')
 t.evaluate("document.getElementById('lease').closest('details').open=true")
 t.fill('#lease','Paint costs require a receipt. Pets allowed.')
 assert t.locator('#hits p').count()==1
 for room in ['Hall','Kitchen']:
  for field in ['first','last']:
   t.set_input_files('#'+field,dict(name='test.png',mimeType='image/png',buffer=img))
  t.wait_for_function('pics.every(Boolean)')
  t.fill('#room',room)
  t.click('#keep')
 t.evaluate('window.printed=false')
 t.click('#print')
 t.wait_for_function('window.printed')
 assert t.locator('#paper img').count()==6
 assert 'Kitchen' in t.inner_text('#paper')
 assert 'Pets allowed' not in t.inner_text('#paper')
 t.click('#start')
 assert not t.locator('#paper img').count() and not t.locator('#saved button').count()
 assert not errors,errors
 print('two room report, lease excerpts and clearing passed')
 t.context.set_offline(False)
 t.route('https://rentproof.test/',lambda route:route.fulfill(content_type='text/html',body=Path('index.html').read_text()))
 t.goto('https://rentproof.test/')
 t.click('#start')
 t.set_input_files('#first',dict(name='fixture.png',mimeType='image/png',buffer=img))
 t.wait_for_function('!!pics[0]')
 t.fill('#room','Study');t.fill('#arrive','2026-01-10')
 with t.expect_download() as dl:t.click('#archive')
 record=dl.value.path().read_bytes()
 t.reload()
 def restore(data):
  t.set_input_files('#restore',dict(name='study.json',mimeType='application/json',buffer=data))
 restore(record.replace(b'Study',b'Other'))
 t.wait_for_selector('#receipt:text("Record rejected")')
 restore(record)
 t.wait_for_selector('#receipt:text("Checksum matched")')
 assert t.input_value('#room')=='Study' and t.input_value('#arrive')=='2026-01-10'
 assert not errors,errors
 print('tamper check, export and restore after reload passed')
 t.click('#start')
 t.fill('#deposit','9000')
 t.locator('#ledger input').first.fill('Lock')
 t.locator('#ledger input').nth(1).fill('600')
 t.click('#add')
 t.locator('#ledger input').nth(2).fill('Paint')
 t.locator('#ledger input').nth(3).fill('700')
 t.select_option('#focus','C2')
 t.locator('#ledger button').first.click()
 assert t.input_value('#focus')=='C2'
 t.evaluate('window.print=()=>window.printed=true')
 t.click('#print')
 t.wait_for_function('window.printed')
 assert 'No photo linked' in t.inner_text('#report')
 assert '₹8,300' in t.inner_text('#report')
 assert not t.locator('#paper img').count()
 t.locator('#ledger button').first.click()
 assert t.input_value('#focus')==''
 print('no-photo statement and stable charge selection passed')
 b.close()
