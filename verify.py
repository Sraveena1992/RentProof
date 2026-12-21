from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium' if Path('/usr/bin/chromium').exists() else None,args=['--no-sandbox'])
 t=b.new_page(viewport={'width':390,'height':850})
 errors=[]
 t.set_default_timeout(4000)
 t.on('pageerror',lambda e:errors.append(str(e)))
 t.set_content(Path('index.html').read_text())
 assert t.evaluate('document.documentElement.scrollWidth<=390')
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
 b.close()
