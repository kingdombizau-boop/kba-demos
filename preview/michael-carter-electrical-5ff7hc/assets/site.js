/* T12 behaviour: header state, mobile menu, scroll reveals, breaker switch-on, parallax, process line, checklist, accent. */
{
const R=document.documentElement,$=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;

/* accent: ?accent=hex or SITE.accent; text on it flips by lightness */
const setAccent=v=>{if(!v)return;v=String(v).trim();const hex=/^#?[0-9a-f]{6}$/i.test(v)?(v[0]==='#'?v:'#'+v):null;if(!hex)return;
 const n=parseInt(hex.slice(1),16),c=[n>>16,(n>>8)&255,n&255].map(x=>{x/=255;return x<=.03928?x/12.92:((x+.055)/1.055)**2.4});
 const L=.2126*c[0]+.7152*c[1]+.0722*c[2];R.style.setProperty('--accent',hex);R.dataset.accentTone=L>.4?'light':'dark'};
setAccent(new URLSearchParams(location.search).get('accent')||(window.SITE&&SITE.accent));

/* header offset for the 100vh hero, scrolled state, menu */
const top=$('.top'),hero=$('.hero');
const setTop=()=>{if(hero)R.style.setProperty('--top',Math.round(hero.getBoundingClientRect().top+scrollY)+'px')};
setTop();addEventListener('resize',setTop);
const onScroll=()=>top&&top.classList.toggle('scrolled',scrollY>10);
addEventListener('scroll',onScroll,{passive:true});onScroll();
const menu=$('.menu');
if(menu)menu.addEventListener('click',()=>{const o=top.classList.toggle('open');menu.setAttribute('aria-expanded',String(o))});

/* stagger children marked data-stagger */
$$('[data-stagger]').forEach(p=>[...p.children].forEach((c,i)=>{c.classList.add('rv');c.style.setProperty('--i',i)}));

/* reveal on scroll */
const rv=$$('.rv');
if('IntersectionObserver' in window&&!calm){
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('seen');io.unobserve(e.target)}}),{threshold:.12,rootMargin:'0px 0px -40px 0px'});
 rv.forEach(el=>io.observe(el));
}else rv.forEach(el=>el.classList.add('seen'));

/* breakers flip on */
const rail=$('.rail');if(rail)setTimeout(()=>rail.classList.add('on'),calm?0:900);

/* marquee: duplicate the track once so it loops */
$$('.marquee .track').forEach(t=>{t.innerHTML+=t.innerHTML;t.querySelectorAll('figure').forEach((f,i)=>{if(i>=t.children.length/2)f.setAttribute('aria-hidden','true')})});

/* faceplate follows the pointer a little */
const plate=$('.plate');
if(plate&&!calm&&matchMedia('(pointer:fine)').matches){
 const hb=plate.closest('.hero');
 hb.addEventListener('mousemove',e=>{const r=hb.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;plate.style.transform=`rotate(${1.2+x*3}deg) translate(${x*14}px,${y*10}px)`});
 hb.addEventListener('mouseleave',()=>plate.style.transform='');
}

/* parallax photos and process line */
const px=$$('[data-px]'),tl=$('.tl');
const tick=()=>{
 const h=innerHeight;
 px.forEach(img=>{const r=img.parentElement.getBoundingClientRect();if(r.bottom<0||r.top>h)return;const k=(r.top+r.height/2-h/2)/h;img.style.transform=`translateY(${(-k*8).toFixed(2)}%)`});
 if(tl){const r=tl.getBoundingClientRect();const p=Math.min(1,Math.max(0,(h*.6-r.top)/r.height));tl.style.setProperty('--p',(p*100).toFixed(1)+'%')}
};
if(!calm&&(px.length||tl)){let q=0;addEventListener('scroll',()=>{if(!q){q=requestAnimationFrame(()=>{tick();q=0})}},{passive:true});tick()}
else if(tl)tl.style.setProperty('--p','100%');

/* breaker checklist */
const sb=$('.sb');
if(sb){const brs=[...sb.querySelectorAll('.br')],lcd=sb.querySelector('.lcd span'),msg=sb.querySelector('.sb-foot p');
 const upd=()=>{const n=brs.filter(b=>b.getAttribute('aria-pressed')==='true').length,all=n===brs.length;lcd.textContent=`${n}/${brs.length} on`;sb.classList.toggle('done',all);msg.textContent=all?'All switched on. You’re ready to call.':'Flip a breaker for each one you’ve done.'};
 brs.forEach(b=>b.addEventListener('click',()=>{b.setAttribute('aria-pressed',String(b.getAttribute('aria-pressed')!=='true'));upd()}));upd();}

/* reviews slider: snap scroller with rocker buttons, LED dots and a gentle autoplay */
const tr=$('.rtrack');
if(tr){const cards=[...tr.children],leds=[...document.querySelectorAll('.leds button')];let cur=0,timer=0;
 const go=i=>{cur=(i+cards.length)%cards.length;tr.scrollTo({left:cards[cur].offsetLeft-tr.offsetLeft-4,behavior:calm?'auto':'smooth'})};
 const mark=()=>{const x=tr.scrollLeft;let best=0,d=1e9;cards.forEach((c,i)=>{const dd=Math.abs(c.offsetLeft-tr.offsetLeft-4-x);if(dd<d){d=dd;best=i}});cur=best;cards.forEach((c,i)=>c.classList.toggle('cur',i===cur));leds.forEach((l,i)=>l.setAttribute('aria-current',String(i===cur)))};
 tr.addEventListener('scroll',()=>requestAnimationFrame(mark),{passive:true});mark();
 $('.rk.prev').addEventListener('click',()=>go(cur-1));$('.rk.next').addEventListener('click',()=>go(cur+1));
 leds.forEach((l,i)=>l.addEventListener('click',()=>go(i)));
 tr.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();go(cur+1)}if(e.key==='ArrowLeft'){e.preventDefault();go(cur-1)}});
 const play=()=>{if(calm)return;clearInterval(timer);timer=setInterval(()=>{const end=tr.scrollLeft+tr.clientWidth>=tr.scrollWidth-8;go(end?0:cur+1)},5000)};
 const stop=()=>clearInterval(timer);
 const box=tr.closest('.revs');box.addEventListener('mouseenter',stop);box.addEventListener('mouseleave',play);box.addEventListener('focusin',stop);box.addEventListener('touchstart',stop,{passive:true});play();}

/* checklist */
const ck=$('.check ul');
if(ck){const boxes=[...ck.querySelectorAll('input')],m=$('.meter i'),c=$('.count'),btn=$('.check .ready');
 const upd=()=>{const n=boxes.filter(b=>b.checked).length;m.style.width=(n/boxes.length*100)+'%';c.textContent=n===boxes.length?'All set. Call me.':`${n} of ${boxes.length} ready`;if(btn)btn.classList.toggle('acc',n===boxes.length)};
 ck.addEventListener('change',upd);upd();}
}
