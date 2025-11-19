// Basic client-side behavior: theme toggle, smooth scroll, small helpers
(function(){
  // Set current year in footer
  document.addEventListener('DOMContentLoaded', function(){
    const now = new Date();
    const footerStampEl = document.getElementById('footerStamp');
    if(footerStampEl){
      const month = now.toLocaleString(undefined, {month:'long'});
      const year = now.getFullYear();
      footerStampEl.textContent = `${month} ${year}`;
    }
    const navCollapseEl = document.getElementById('mainNav');
    const navToggler = document.querySelector('.navbar-toggler');
    const brandLink = document.querySelector('.navbar-brand');
    const themeToggleBtn = document.getElementById('themeToggle');

    function collapseNav(){
      if(!navCollapseEl) return;
      if(navCollapseEl.classList.contains('show')){
        const instance = bootstrap.Collapse.getInstance(navCollapseEl) || new bootstrap.Collapse(navCollapseEl, {toggle:false});
        instance.hide();
      }
    }

    // Theme init
    // initial theme is applied early in the head script; ensure button state updates
    updateThemeButton();

    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(a=>{
      a.addEventListener('click', function(ev){
        const href = this.getAttribute('href');
        if(href.length>1 && href.startsWith('#')){
          const target = document.querySelector(href);
          if(target){
            ev.preventDefault();
            target.scrollIntoView({behavior:'smooth', block:'start'});
            // close navbar on mobile
            collapseNav();
          }
        }
      });
    });

    if(brandLink){
      brandLink.addEventListener('click', function(ev){
        ev.preventDefault();
        window.scrollTo({top:0, behavior:'smooth'});
        collapseNav();
      });
    }

    document.addEventListener('click', function(ev){
      if(!navCollapseEl || !navCollapseEl.classList.contains('show')) return;
      const target = ev.target;
      if(navCollapseEl.contains(target)) return;
      if(navToggler && navToggler.contains(target)) return;
      collapseNav();
    });

    if(themeToggleBtn){
      themeToggleBtn.addEventListener('click', function(){
        collapseNav();
      });
    }

    // Contact form (no backend) — simple client-side check
    const form = document.getElementById('contactForm');
    if(form){
      form.addEventListener('submit', function(ev){
        ev.preventDefault();
        // Show a thank-you toast/modal or just dismiss
        const contactModalEl = document.getElementById('contactModal');
        const bsModal = bootstrap.Modal.getInstance(contactModalEl) || new bootstrap.Modal(contactModalEl);
        bsModal.hide();
        alert('Thanks! Your message was recorded locally (no backend configured).');
        form.reset();
      });
    }

  });

  // Theme toggle button
  const themeToggle = document.getElementById('themeToggle');
  if(themeToggle){
    themeToggle.addEventListener('click', function(){
      const root = document.documentElement;
      const cur = root.getAttribute('data-theme') || 'light';
      const next = cur === 'light' ? 'dark' : 'light';
      // apply a short transition for smoothness
      root.classList.add('theme-transition');
      root.setAttribute('data-theme', next);
      localStorage.setItem('tt-theme', next);
      setTimeout(()=> root.classList.remove('theme-transition'), 300);
      updateThemeButton();
    });
  }

  function updateThemeButton(){
    const btn = document.getElementById('themeToggle');
    const cur = document.documentElement.getAttribute('data-theme') || 'light';
    if(btn){
      btn.setAttribute('aria-label', cur === 'light' ? 'Switch to dark mode' : 'Switch to light mode');
    }
  }

})();

// Reveal on scroll (simple IntersectionObserver)
(function(){
  if('IntersectionObserver' in window){
    const obs = new IntersectionObserver((entries)=>{
      entries.forEach(entry=>{
        if(entry.isIntersecting){
          const delay = entry.target.dataset.delay ? parseInt(entry.target.dataset.delay, 10) : 0;
          setTimeout(()=>entry.target.classList.add('visible'), delay);
          obs.unobserve(entry.target);
        }
      });
    },{threshold:0.12});

    document.querySelectorAll('.reveal').forEach(el=>obs.observe(el));
  } else {
    // fallback: simply show
    document.querySelectorAll('.reveal').forEach(el=>el.classList.add('visible'));
  }
})();