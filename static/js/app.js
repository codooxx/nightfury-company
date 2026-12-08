document.querySelector('[data-menu]')?.addEventListener('click',()=>document.querySelector('[data-nav]')?.classList.toggle('open'));
document.querySelector('[data-sidebar-toggle]')?.addEventListener('click',()=>document.querySelector('[data-sidebar]')?.classList.toggle('open'));
document.querySelector('[data-table-search]')?.addEventListener('input',e=>{const q=e.target.value.toLowerCase();document.querySelectorAll('[data-table] tbody tr').forEach(r=>r.style.display=r.innerText.toLowerCase().includes(q)?'':'none')});

