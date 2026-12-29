(function(){
  var q=document.getElementById('gr-q'),o=document.getElementById('gr-o'),n=document.getElementById('gr-n'),nada=document.getElementById('gr-nada'),tuto=document.getElementById('gr-tutorial');
  var fs=[].slice.call(document.querySelectorAll('.gr-f')),chips=[].slice.call(document.querySelectorAll('.gr-chip')),lista=document.getElementById('gr-lista'),g='';
  function plano(s){return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim()}
  fs.forEach(function(f,i){f._i=i;f._n=plano(f.querySelector('b').textContent)});
  function filtrar(){
    var t=plano(q.value),ps=t?t.split(' '):[],v=0,of=o.value,orden=[];
    fs.forEach(function(f){
      var b=' '+f.dataset.b,ok=(!g||f.dataset.g===g)&&(!of||f.dataset.o.split('|').indexOf(of)>=0)&&ps.every(function(p){return b.indexOf(' '+p)>=0});
      f.hidden=!ok;if(ok)v++;
      f._p=!t?0:f._n===t?0:f._n.indexOf(t)===0?1:(' '+f._n).indexOf(' '+t)>=0?2:3;orden.push(f);
    });
    orden.sort(function(a,b){return a._p-b._p||a._i-b._i}).forEach(function(f){lista.insertBefore(f,nada)});
    n.textContent=v;nada.hidden=v>0;tuto.hidden=!!(t||g||of);
  }
  function abrir(){
    var f=location.hash.length>1&&document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if(f&&f.classList.contains('gr-f')){if(f.hidden){q.value='';o.value='';poner('')}f.open=true;f.scrollIntoView()}
  }
  function poner(x){g=x;chips.forEach(function(c){var s=c.dataset.g===x;c.classList.toggle('on',s);c.setAttribute('aria-pressed',s)});filtrar()}
  chips.forEach(function(c){c.addEventListener('click',function(){poner(c.dataset.g)})});
  q.addEventListener('input',filtrar);o.addEventListener('change',filtrar);addEventListener('hashchange',abrir);
  var ini=new URLSearchParams(location.search).get('q');if(ini)q.value=ini;
  poner('');abrir();
})();
