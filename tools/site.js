(()=>{
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.rv').forEach(el=>reduce?el.classList.add('in'):io.observe(el));
const words=document.querySelectorAll('.tagline .w');
if(reduce){words.forEach(w=>w.classList.add('on'))}else{
 const wo=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('on');wo.unobserve(e.target)}}),{rootMargin:'0px 0px -40% 0px'});
 words.forEach(w=>wo.observe(w));
}
const body=document.body,btn=document.querySelector('.menu-btn');
if(btn){btn.addEventListener('click',()=>{const o=body.classList.toggle('menu-open');btn.setAttribute('aria-expanded',o);btn.setAttribute('aria-label',o?'Close menu':'Open menu');
 document.querySelectorAll('.panel a').forEach((a,i)=>a.style.transitionDelay=o?Math.min(i*60,340)+'ms':'0ms')});
 document.querySelectorAll('.panel a').forEach(a=>a.addEventListener('click',()=>{body.classList.remove('menu-open');btn.setAttribute('aria-expanded',false)}));}
})();
