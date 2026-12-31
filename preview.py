from pathlib import Path
import base64,json
ux=Path('src/pages/index/index.ux').read_text()
js=ux.split('<script>')[1].split('</script>')[0].split("const letters")[1]
css=ux.split('<style>')[1].split('</style>')[0]
voices=[base64.b64encode(p.read_bytes()).decode() if p.exists() else '' for p in [Path(f'src/common/voice/{i}.mp3') for i in range(2000)]]
html="""<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>腕上单词 · 交互预览</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#101518;color:#d5e0e3;font-family:system-ui;display:grid;justify-items:center;align-content:center;min-height:100vh}
div,text{display:flex;flex-shrink:0}text{align-items:center;cursor:pointer;justify-content:center;user-select:none}
.root{border-radius:95px;box-shadow:0 0 0 7px #343c42,0 15px 60px #0008;overflow:hidden;touch-action:none}
p{margin:25px auto;font-size:14px;color:#b0bdc2;text-align:center}button{background:none;color:#99f4cd;border:0;cursor:pointer;font-size:15px}
"""+css+"""</style><p>腕上单词　 /　 REDMI Watch 6</p><section><div class="root"></div></section><p>点英文重听 · 左滑设置 · 右滑返回　<button onclick="p.toggle();show()">切换页面</button><br>亮屏仅在手表生效，预览进度保存在浏览器中</p>
<script>
const groups="""+Path('src/common/words.js').read_text()[15:]+"""
const metrics="""+Path('src/common/metrics.js').read_text()[15:]+"""
const sounds="""+json.dumps(voices)+"""
const storage={get(o){try{o.success(localStorage.getItem('watch13'))}catch(e){o.fail()}},set(o){try{localStorage.setItem('watch13',o.value);o.success()}catch(e){o.fail()}}}
const brightness={setKeepScreenOn(){}}
const audio={stop(){if(this.clip)this.clip.pause()},play(){const clip=this.clip=new Audio('data:audio/mpeg;base64,'+sounds[parseInt(this.src.split('/').pop())])
 clip.onended=()=>{if(this.clip===clip){this.onended();show()}}
 clip.play().catch(()=>{if(this.clip===clip){this.onerror();show()}})}}
const letters"""+js.replace('export default','const p =')+"""
Object.assign(p,p.private)
const root=document.querySelector('.root')
for(const name of ['question','speak']){const original=p[name];p[name]=()=>{original.call(p);show()}}
function show(){
 const rows=[0,2].map(k=>'<div class="pair">'+[k,k+1].map(i=>`<div class="row" onclick="p.pick(${i});show()" style="background:${p['bg'+i]}"><text class="tag">${p['tag'+i]}</text><text class="answer">${p['a'+i]}</text><text class="sub">${p['b'+i]}</text></div>`).join('')+'</div>').join('')
 const times=[10,20,30].map(n=>`<text class="time" style="background:${p['t'+n]}" onclick="p.duration(${n});show()">${n} 秒</text>`).join('')
 const menu=`<text class="title">设置</text><text class="stats">${p.stats}</text><text class="caption">${p.lightLabel}</text><div class="times">${times}</div>
 <div class="action" onclick="p.autoRead();show()"><text class="label">自动朗读</text><text class="setting" style="color:${p.autoColor}">${p.autoLabel}</text></div>
 <text class="action review" onclick="p.review();show()">${p.reviewLabel}</text><text class="back" onclick="p.toggle();show()">返回答题</text>`
 const quiz=`<text class="word" onclick="p.speak()" style="color:${p.wordColor};font-size:${p.size}px">${p.word}</text>
 <div class="ipa" onclick="p.speak()" style="color:#a7dcd4;font:27px Arial"><img class="speaker" src="data:image/png;base64,"""+base64.b64encode(Path('src/common/listen.png').read_bytes()).decode()+"""">/${entry(p.id)[2]}/</div>${rows}<text class="bottom" style="color:${p.tone}" onclick="p.advance();show()">${p.hint}</text>`
 root.innerHTML=`<div class="body"><div class="panel">${p.menu?menu:quiz}</div></div>`
}
let x=null,swiped=false
root.onpointerdown=e=>{x=e.clientX;swiped=false}
root.onpointerup=e=>{if(x===null)return;let d=e.clientX-x;x=null;if(Math.abs(d)>44){swiped=true;p.swipe({direction:d<0?'left':'right'});show()}}
root.addEventListener('click',e=>{if(swiped)e.stopPropagation()},true)
onresize=()=>document.querySelector('section').style.zoom=Math.min(1,(innerWidth-32)/432,(innerHeight-145)/514)
onresize();p.onInit();show()
</script></html>"""
html+='\n<!--'+Path('src/common/NOTICE.txt').read_text()+'-->'
Path('../outputs/Gaokao-1.3.html').write_text(html)
