const {JSDOM}=require('jsdom');const fs=require('fs');
const html=fs.readFileSync('/home/claude/aiami-afiliados-dashboard/index.html','utf8').replace(/<link[^>]*>/g,'');
const errs=[];const dom=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,url:'https://x.test/',beforeParse(w){w.addEventListener('error',e=>errs.push(e.message));w.confirm=()=>true}});
const w=dom.window,d=w.document;
console.log('errs',errs);
console.log([...d.querySelectorAll('.st')].map(b=>b.textContent.replace(/\n/g,' ')));
console.log('alert',d.getElementById('alert').textContent.slice(0,160));
for(const k of ['v','c','t','s','m']){w.go(k);console.log(k,'cards',d.querySelectorAll('#view .c').length,'errs',errs.length)}
w.go('s');console.log(d.querySelector('#view .c').textContent.slice(0,200));
w.go('c');d.getElementById('q').value='nandaa';d.getElementById('q').dispatchEvent(new w.Event('input'));console.log('busca',d.querySelectorAll('#view .c').length);
w.go('m');console.log('msg',d.getElementById('mt').value.length);
