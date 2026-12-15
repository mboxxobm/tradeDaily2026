import json,html
from pathlib import Path
D=sorted(json.loads(Path('days.json').read_text()),key=lambda d:d['date'],reverse=True)
assert len(set(d['date'] for d in D))==len(D)
e=html.escape
def yen(n):return f'{n:+,}円'
def cash(n):return f'<b class="{"up" if n>=0 else "down"}">{yen(n)}</b>'
note='JST・費用前。実績は全約定、事例は抜粋。成功は復習候補で、ルール遵守は別に評価。試算は後から条件を変えた仮定で、別案同士は合算しません。'
m=['# トレード復習帳','[スマホ版](https://mboxxobm.github.io/tradeDaily2026/reviews/) ・ [呼び出し文](prompt.txt)',note]
o=['''<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>トレード復習帳</title><style>
*{box-sizing:border-box}body{margin:0 auto;max-width:780px;background:#f2f4f6;color:#14273d;font:16px/1.65 system-ui;padding:18px}header{background:#122c42;color:white;padding:22px;border-radius:17px}h1,h2,p{margin:5px 0 10px}h1{font-size:25px}h2{font-size:20px}small,footer{font-size:14px}header small{color:#a7dfdb}button,input{font:inherit;background:white;color:inherit;border:1px solid #ccd5dd;border-radius:10px;padding:9px}button{flex:1;cursor:pointer}button.on{background:#146e68;color:white}input{width:100%;margin:12px 0 7px}nav,.row{display:flex;gap:6px;justify-content:space-between;flex-wrap:wrap}section{margin:22px 0}article,details{padding:14px;background:white;border-radius:12px;margin:8px 0}details{background:#e2ebf6}summary{cursor:pointer;font-weight:650}b{font-variant-numeric:tabular-nums;white-space:nowrap}.down{color:#b53736}.up{color:#007461}em{font-style:normal;color:#42617a;font-size:14px}a{color:#066660}footer{padding:14px;background:#fff;white-space:pre-wrap}strong{font-size:24px}#count{font-size:14px;margin-top:8px}</style>
<header><small>TRADE DAILY　/　REVIEW</small><h1>トレード復習帳</h1><div id="total"></div></header><input id="query" type="search" placeholder="日付・銘柄・キーワード" aria-label="事例検索"><nav>'''+''.join(f'<button>{k}</button>' for k in ['全部','失敗','成功','検証','試算'])+'</nav><div id="count"></div><small>'+note+'</small>']
for d in D:
 t=d['date'];n=d['actual'];url=f'https://github.com/mboxxobm/tradeDaily2026/blob/main/diaries/{t}/diary_{t.replace("-","")}.md'
 m+=['## '+t+'　実績 '+yen(n),d['title']+'　[日誌]('+url+')','次回　'+d['check']]
 o.append(f'<section data-date="{t}" data-net="{n}"><div class="row"><a href="{url}">{t} ↗</a><span>日計 {cash(n)}</span></div><h2>{e(d["title"])}</h2>次回　{e(d["check"])}')
 for k,i,c,a,x,r,v in d['cases']:
  m.append(f'- **{k} {i} {c} {a} {yen(x)}**　{r} {v}')
  o.append(f'<article data-kind="{k}"><div class="row"><em>{k}　{e(i)}</em>{cash(x)}</div><b>{e(c)}</b>　{e(a)}<p>{e(r)}</p><em>確認　{e(v)}</em></article>')
 for title,vals,why in d['plans']:
  diff=sum(vals);z=n+diff
  m.append(f'**試算　{title}　{yen(z)}（差額 {yen(diff)}）**　{why}')
  o.append(f'<details data-kind="試算"><summary>試算　{cash(z)}　差額 {cash(diff)}</summary>{e(title)}<p>{e(why)}</p>実績 {yen(n)}　'+'　'.join(map(yen,vals))+'</details>')
 o.append('</section>')
prompt=Path('prompt.txt').read_text()
m+=['## 次回の依頼文',prompt]
o.append('''<details><summary>次回の依頼文を表示</summary><footer>'''+e(prompt)+'''</footer></details><script>
const q=document.querySelector('input'),buttons=[...document.querySelectorAll('button')];let kind='全部';
function show(){let net=0,n=0,count=0;
for(let s of document.querySelectorAll('section')){let found=false;
for(let a of s.querySelectorAll('[data-kind]')){let ok=(kind=='全部'||a.dataset.kind==kind)&&q.value.trim().toLowerCase().split(/\\s+/).every(w=>(s.dataset.date+' '+s.querySelector('h2').textContent+' '+a.textContent).toLowerCase().includes(w));a.hidden=!ok;if(ok){found=true;count++}if(a.tagName=='DETAILS')a.open=kind=='試算'}
s.hidden=!found;if(found){n++;net+=Number(s.dataset.net)}}
buttons.forEach(b=>b.classList.toggle('on',b.textContent==kind));document.querySelector('#total').innerHTML='該当 '+n+' 日の全取引実績<br><strong>'+net.toLocaleString('ja-JP')+'円</strong>';document.querySelector('#count').textContent=count?count+' 件表示 ・ 日計は抽出外の取引も含む':'該当する記録がありません'}
buttons.forEach(b=>b.onclick=()=>{kind=b.textContent;show()});q.oninput=show;show()
</script></html>''')
Path('index.html').write_text(''.join(o))
Path('README.md').write_text('\n\n'.join(m))
