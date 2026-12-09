// Site-wide counts in the page header: projects, volunteers, commits.
(function(){
  var el=document.getElementById('stats');
  if(!el)return;
  if(!document.getElementById('stats-css')){
    var st=document.createElement('style');st.id='stats-css';
    st.textContent='.stats{display:flex;flex-wrap:wrap;gap:18px;margin-top:10px;font-size:14px;opacity:.92}.stats b{font:800 16px Archivo,sans-serif;margin-right:4px}.stats a{color:inherit;text-decoration:none}.stats a:hover{text-decoration:underline}';
    document.head.appendChild(st);
  }
  Promise.all([
    fetch('projects.json',{cache:'no-store'}).then(function(r){return r.json()}).catch(function(){return []}),
    fetch('volunteers.json',{cache:'no-store'}).then(function(r){return r.json()}).catch(function(){return {volunteers:[]}})
  ]).then(function(d){
    var p=d[0]||[],v=(d[1]&&(d[1].volunteers||d[1]))||[];
    var np=p.filter(function(x){return x.status!=='closed'}).length;
    var people=new Set(v.map(function(x){return x.github||x.name})).size;
    var commits=v.reduce(function(s,x){return s+(x.commits||0)},0);
    function item(n,one,many,href){return '<a href="'+href+'"><b>'+n.toLocaleString()+'</b>'+(n===1?one:many)+'</a>'}
    function plain(n,one,many){return '<span><b>'+n.toLocaleString()+'</b>'+(n===1?one:many)+'</span>'}
    el.innerHTML=item(np,'project','projects','./')+item(people,'volunteer','volunteers','volunteers.html')+plain(commits,'commit','commits');
  });
})();
