(function(){var YM='',TG='https://t.me/Scene_uz',P=location.pathname,d=document;
if(YM){(function(m,e,t,r,i,k,a){m[i]=m[i]||function(){(m[i].a=m[i].a||[]).push(arguments)};m[i].l=1*new Date();k=e.createElement(t);a=e.getElementsByTagName(t)[0];k.async=1;k.src=r;a.parentNode.insertBefore(k,a)})(window,d,'script','https://mc.yandex.ru/metrika/tag.js','ym');ym(+YM,'init',{clickmap:true,trackLinks:true,accurateTrackBounce:true})}
function goal(n){try{if(YM)ym(+YM,'reachGoal',n)}catch(x){}}
var src='';try{src=sessionStorage.getItem('src');if(!src){var q=new URLSearchParams(location.search);src=(q.get('utm_source')||(d.referrer?new URL(d.referrer).hostname:'прямой заход'))+' → '+P;sessionStorage.setItem('src',src)}}catch(x){}
var f=d.querySelector('.frm');
function mode(){return f.querySelector('[name=mode]:checked').value}
function sync(){var m=mode();f.setAttribute('data-mode',m);['what','price'].forEach(function(n){var i=f.elements[n];i.placeholder=i.getAttribute('data-'+m)})}
function v(n){return String(f.elements[n].value||'').trim()}
if(f){sync();f.addEventListener('change',function(x){if(x.target.name==='mode')sync()});
f.addEventListener('submit',function(ev){ev.preventDefault();var m=mode(),ph=v('phone'),n=ph.replace(/\D/g,''),er=f.querySelector('.err'),uz=f.getAttribute('data-lang')==='uz';
if(n.length===9)n='998'+n;if(n.length!==12||n.indexOf('998')!==0){er.hidden=false;f.elements.phone.setAttribute('aria-invalid','true');f.elements.phone.focus();return}
er.hidden=true;f.elements.phone.removeAttribute('aria-invalid');var b=f.querySelector('button');b.disabled=true;f.querySelector('.bad').hidden=true;
var hi=uz?(m==='s'?'Assalomu alaykum! Asbob sotmoqchiman':'Assalomu alaykum! Ishlatilgan asbob izlayapman'):(m==='s'?'Здравствуйте! Хочу продать инструмент':'Здравствуйте! Ищу б/у инструмент');
var txt=hi+': '+v('instr')+(v('what')?'\n'+v('what'):'')+(v('price')?'\n'+(uz?"Summa: ":'Сумма: ')+v('price'):'')+(v('name')?'\n'+v('name'):'')+'\n+'+n+'\n(musiqabozor.uz)';
[].forEach.call(f.querySelectorAll('[data-tg]'),function(a){a.href=TG+'?text='+encodeURIComponent(txt)});
var end=false,done=function(ok){if(end)return;end=true;clearTimeout(tm);b.disabled=false;goal(ok?'lead_'+(m==='s'?'sell':'buy'):'lead_fail');
if(ok){f.classList.add('sent');f.querySelector('.ok').hidden=false}else f.querySelector('.bad').hidden=false};
var tm=setTimeout(function(){done(false)},12000);
fetch('https://formsubmit.co/ajax/ecd414cfa1018c61a0552f787f755735',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({_subject:'MusiqaBozor: '+(m==='s'?'ПРОДАЮТ':'ИЩУТ')+' — '+v('instr')+' +'+n,_template:'table',_captcha:'false','Тип':m==='s'?'Хочет продать':'Хочет купить','Инструмент':v('instr'),'Описание':v('what')||'—','Сумма':v('price')||'—','Имя':v('name')||'—','Телефон':'+'+n,'Страница':'musiqabozor.uz'+P,'Откуда пришёл':src||'—','Язык':uz?'uz':'ru'})}).then(function(r){return r.json()}).then(function(j){done(String(j.success)==='true')}).catch(function(){done(false)})})}
d.addEventListener('click',function(ev){var a=ev.target.closest&&ev.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'',m=a.getAttribute('data-m');
if(m&&f){f.querySelector('[name=mode][value='+m+']').checked=true;sync()}
if(h.indexOf('tel:')===0)goal('call');else if(h.indexOf('t.me/')>0)goal('telegram')})})();
