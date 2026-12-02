(()=>{
const r=document.documentElement,sv=localStorage.getItem('theme');
if(sv)r.dataset.theme=sv;else if(matchMedia('(prefers-color-scheme:dark)').matches)r.dataset.theme='dark';
document.addEventListener('DOMContentLoaded',()=>{
 const b=document.getElementById('tg');
 if(b){b.onclick=()=>{const d=r.dataset.theme==='dark'?'light':'dark';r.dataset.theme=d;localStorage.setItem('theme',d)}}
 const KW=/\b(public|private|protected|static|final|class|interface|extends|implements|abstract|void|int|long|double|float|boolean|char|byte|short|new|return|if|else|for|while|do|switch|case|break|continue|try|catch|finally|throw|throws|this|super|import|package|null|true|false|instanceof|default|enum|synchronized|volatile|transient|var)\b/g;
 document.querySelectorAll('pre.java').forEach(p=>{
  const raw=p.textContent.replace(/^\n/,'').replace(/\s+$/,'');
  const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');
  const re=/(\/\/[^\n]*|\/\*[\s\S]*?\*\/)|("(?:\\.|[^"\\])*")|(\b[A-Z][A-Za-z0-9_]*\b)|(\b\d+(?:\.\d+)?[LlFfDd]?\b)|([A-Za-z_]\w*)|([\s\S])/g;
  let o='',m;
  while((m=re.exec(raw))){
   if(m[1])o+='<span class="c">'+esc(m[1])+'</span>';
   else if(m[2])o+='<span class="s">'+esc(m[2])+'</span>';
   else if(m[3])o+=(m[3].match(KW)?'<span class="k">':'<span class="t">')+esc(m[3])+'</span>';
   else if(m[4])o+='<span class="n">'+m[4]+'</span>';
   else if(m[5])o+=m[5].match(KW)&&m[5].length==m[5].match(KW)[0].length?'<span class="k">'+m[5]+'</span>':m[5];
   else o+=esc(m[6]);
  }
  p.innerHTML='<code>'+o+'</code>';
 });
 document.querySelectorAll('pre').forEach(p=>{
  const c=document.createElement('button');c.className='copy';c.textContent='copy';
  c.onclick=()=>{navigator.clipboard.writeText(p.innerText.replace(/copy$/,''));c.textContent='copied';setTimeout(()=>c.textContent='copy',1200)};
  p.appendChild(c);
 });
 const links=[...document.querySelectorAll('aside a[data-h]')];
 const hs=links.map(a=>document.getElementById(a.dataset.h));
 const onS=()=>{let i=0;hs.forEach((h,k)=>{if(h&&h.getBoundingClientRect().top<120)i=k});links.forEach((a,k)=>a.classList.toggle('active',k===i))};
 addEventListener('scroll',onS,{passive:true});onS();
 addEventListener('beforeprint',()=>document.querySelectorAll('details').forEach(d=>d.open=true));
});
})();
