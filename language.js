(() => {
 const menus=[...document.querySelectorAll('.language-switch')];
 menus.forEach(menu=>{
  menu.querySelectorAll('a').forEach(link=>{if(location.hash)link.hash=location.hash});
  menu.addEventListener('toggle',()=>{menu.querySelector('summary').setAttribute('aria-expanded',String(menu.open))});
 });
 document.addEventListener('click',event=>{menus.forEach(menu=>{if(!menu.contains(event.target))menu.open=false})});
 document.addEventListener('keydown',event=>{if(event.key==='Escape')menus.forEach(menu=>{if(menu.open){menu.open=false;menu.querySelector('summary').focus()}})});
})();
