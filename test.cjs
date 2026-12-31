const fs = require('fs'), assert = require('assert')
const read = file => fs.readFileSync('src/'+file,'utf8')
const metrics=JSON.parse(read('common/metrics.js').slice(15))
const groups = JSON.parse(read('common/words.js').slice(15))
let data = '', hold = false, done
const storage = {get:o=>o.success(data), set:o=>{data=o.value; if(hold) done=o.success; else o.success()}}
const code = read('pages/index/index.ux').split('<script>')[1].split('</script>')[0].replace(/^import .*$/gm,'').replace('export default','return')
let plays=0, stops=0, light=false
const audio={play(){plays++},stop(){stops++}}, brightness={setKeepScreenOn(o){light=o.keepScreenOn}}
function open() {
  const page = Function('audio','brightness','metrics','groups','storage','setTimeout','clearTimeout',code)(audio,brightness,metrics,groups,storage,(fn,ms)=>{assert([10000,20000,30000,600,150].includes(ms));fn.ms=ms;return fn},()=>{})
  Object.assign(page,page.private)
  page.onInit()
  return page
}
let p = open()
function proceed(){
 if(p.timer===null) { p.advance(); return }
 const word=p.word, total=p.state.total
 assert.equal(p['bg'+p.correct],'#078348')
 p.advance(); p.toggle(); p.pick(p.correct)
 assert(!p.menu && p.word===word && total===p.state.total)
 p.timer(); assert(!p.locked && p.timer===null)
}
const seen = new Set()
for(let i=0;i<2000;i++) {
  assert(!seen.has(p.word)); seen.add(p.word)
  assert.equal(new Set([p.a0,p.a1,p.a2,p.a3]).size,4)
  const [word,meaning,ipa,secondary]=groups[Math.floor(p.id/20)].split(' ')[p.id%20].split(':')
  assert.equal(secondary,p['b'+p.correct]);assert(secondary && secondary!==meaning);assert.equal(word,p.word);assert.equal(meaning,p['a'+p.correct])
  assert.equal(p.symbols.map(g=>String.fromCharCode(Number(g.src.split('/').pop().split('.')[0]))).join(''),'/'+ipa+'/')
  assert(p.symbols.every(g=>g.width && fs.existsSync('src'+g.src)))
  assert(p.symbols.reduce((sum,g)=>sum+g.width,0)<402)
  p.speak(); assert.equal(audio.src,'/common/voice/'+p.id+'.mp3')
  p.swipe({direction:'left'}); assert(p.menu && !p.playing)
  p.swipe({direction:'right'}); assert(!p.menu)
  if(i%3===0) p.advance()
  else p.pick(i%3===1 ? (p.correct+1)%4 : p.correct)
  p.pick(0); assert.equal(p.state.total,i+1)
  if(i%3!==2) assert(p.timer===null && p.locked)
  if(i%11===0) {p.onDestroy();p=open()} else proceed()
}
assert.equal(p.state.round,2); assert.equal(p.state.wrong.length,1334)
const next=p.word
p.toggle();p.review();p.advance();p.advance()
assert.equal(p.state.wrong.length,1334)
for(let i=0;i<1334;i++){p.pick(p.correct);proceed()}
assert(!p.reviewing);assert.equal(next,p.word);assert.equal(open().state.wrong.length,0)
hold=true;p.pick(0);proceed();p.pick(0);hold=false;done();assert.equal(open().state.total,p.state.total)
console.log('PASS 2000 words, choices, scoring, resume, wrong queue, asynchronous writes')

const state=Function('groups','metrics','storage',code.replace('export default','return'))(groups,metrics,storage)
p.state.wrong=Array.from({length:2000},(_,i)=>i);p.save();assert(data.length<800);assert.deepEqual(open().state.wrong,p.state.wrong)
console.log('PASS IPA assets, 2000 wrong answers, save length',data.length)

data=''
p=open()
assert.equal(p.state.seconds,20);assert(!p.state.auto && light)
p.toggle()
for (const secs of [10,20,30]) {
 p.duration(secs);assert.equal(p.lightTimer.ms,secs*1000);p.lightTimer();assert(!light)
 p.wake();assert(light)
}
p.autoRead();p.onDestroy();assert(!light)
p=open();assert.equal(p.state.seconds,30);assert(p.state.auto)
const prior=plays;p.voiceTimer();assert.equal(plays,prior+1);audio.onended();assert(!p.playing)
p.speak();assert.equal(plays,prior+2);audio.onerror();assert(p.hint.includes('失败'))
p.speak();p.onHide();assert(!p.playing && !light);p.onShow();assert(light)
p.swipe({direction:'left'});assert(p.onBackPress());assert(!p.menu)
console.log('PASS tap, replay, swipe, auto-read, errors, brightness timing, persistence, cleanup')
data=''
p=open();p.toggle();p.autoRead();const before=plays;p.toggle()
assert.equal(plays,before+1)
p.toggle();p.autoRead();p.toggle();assert(!p.playing)
p.pick((p.correct+1)%4);p.toggle();p.toggle();assert(p.locked && p.state.wrong.length===1)
p.advance();assert(!p.voiceTimer)
for(const row of groups){
 const words=row.split(' ').map(item=>item.split(':'))
 for(const [w,m,ipa,b] of words){
  assert(m!==b && b.length<=6 && m.length<=5)
  assert(words.filter(([v,x,y,z])=>v!==w && x!==b && z!==b && z!==m).length>=3)
 }
}
console.log('PASS double definitions, distractors, auto after settings, menu state')
