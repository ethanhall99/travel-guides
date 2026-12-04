#!/usr/bin/env python3
"""Export a built guide as a phone-sized PDF (4.5 x 9.75 in pages, links kept).

Usage: python3 to_pdf.py guide.html guide.pdf
Needs Playwright with Chromium (pip install playwright && playwright install chromium).
"""
import os, sys
from playwright.sync_api import sync_playwright
if len(sys.argv) != 3:
    sys.exit(__doc__)
SRC, OUT = sys.argv[1], sys.argv[2]
f='file://'+os.path.abspath(SRC)+'#home'
CSS="""
@page{size:4.5in 9.75in;margin:0.28in 0.22in}
html{scroll-padding-top:0}
body{font-size:15px}
.top,.daybar,.routescroll,footer,.spacer{display:none!important}
[data-view]{display:block!important}
[data-view]+[data-view]{break-before:page}
.wrap{padding:0!important;max-width:none}
.pagehead{padding:0 0 4px!important}
.pagehead h1{font-size:30px}
.facts{margin-top:16px}
.cards{grid-template-columns:minmax(0,1fr)!important;gap:10px;margin:18px 0 0}
.card{min-height:0;padding:14px;flex-direction:row;align-items:center;gap:12px}
.card .ic{margin:0;flex:none}.card h3{font-size:17px;margin:0}.card p{font-size:13px}.card .go{display:none}
.card>span.ic+h3{flex:1}
.scroller{display:block!important;overflow:visible!important;padding:0!important;max-width:none}
.day{display:block;width:auto;margin:0 0 0;border-radius:14px;break-before:page}
.day:first-child{break-before:auto;margin-top:12px}
.sec{break-inside:avoid}
.blk{break-inside:avoid}
.lk{min-height:0;padding:7px 10px}
.area{break-inside:avoid;margin-top:20px}
.list{grid-template-columns:minmax(0,1fr)!important}
.row{min-height:0;padding:9px 12px}
.leg{border-radius:14px}
.leg+.leg{break-before:page}
.hrow{break-inside:avoid;padding:12px 14px}
.leghead{padding:12px 14px}
.fine{margin:12px 0 0}
a{text-decoration:none}
.facts div:last-child{grid-column:1/-1}
.thead{display:none!important}
.hrow{grid-template-columns:minmax(0,1fr)!important;gap:8px!important}
.opt .k{display:block!important}
.opt{padding-top:6px;border-top:1px dashed var(--line)}
*{box-shadow:none!important;transition:none!important;transform:none!important}
"""
with sync_playwright() as p:
    b=p.chromium.launch()
    pg=b.new_page(viewport={'width':420,'height':900})
    pg.goto(f); pg.wait_for_timeout(1200)
    pg.evaluate("""css=>{
      document.documentElement.setAttribute('data-theme','light');
      const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
      document.querySelectorAll('[data-view]').forEach(s=>{const used=s.dataset.view==='home'||document.querySelector('[data-nav="'+s.dataset.view+'"]');s.hidden=!used;if(!used)s.remove();else s.id='sec-'+s.dataset.view});
      document.querySelectorAll('a[href^="#"]').forEach(a=>{const v=a.getAttribute('href').slice(1);if(document.getElementById('sec-'+v))a.setAttribute('href','#sec-'+v)});
      const fine=document.querySelector('.fine'),ph=document.querySelector('#sec-hotels .pagehead');if(fine&&ph&&fine.textContent.trim()){ph.after(fine);fine.style.margin='10px 0 0';fine.style.fontSize='12px'}
    }""", CSS)
    pg.emulate_media(media='print')
    pg.wait_for_timeout(500)
    pg.pdf(path=OUT, prefer_css_page_size=True, print_background=True)
    b.close()
