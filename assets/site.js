// 1OF1 Wealth — shared behaviour: mobile menu, header rule on scroll, enquiry form.
{
  const btn = document.getElementById('menu-btn');
  const nav = document.getElementById('site-nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
      btn.textContent = open ? 'Close' : 'Menu';
    });
  }

  const head = document.querySelector('.site-head');
  const onScroll = () => head && head.classList.toggle('scrolled', window.scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Enquiry form. To connect it, set data-endpoint on the form to a form service URL
  // (for example a Formspree or Basin endpoint) that accepts a JSON POST.
  const form = document.getElementById('enquiry');
  const msg = document.getElementById('form-msg');
  const email = document.querySelector('footer a[href^="mailto:"]')?.textContent || '';

  const show = (html) => { msg.hidden = false; msg.innerHTML = html; msg.focus?.(); };
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  const collect = () => {
    const d = new FormData(form);
    return {
      name: d.get('name') || '', email: d.get('email') || '', phone: d.get('phone') || '',
      city: d.get('city') || '', topics: d.getAll('topics').join(', '),
      when: d.get('when') || '', message: d.get('message') || ''
    };
  };
  const asText = (o) => `Name: ${o.name}\nEmail: ${o.email}\nPhone: ${o.phone}\nCity: ${o.city}\nTopics: ${o.topics}\nBest time: ${o.when}\n\n${o.message}`;

  if (form) {
    form.addEventListener('submit', async (ev) => {
      ev.preventDefault();
      const o = collect();
      if (!o.name.trim() || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(o.email)) {
        show('Please add your name and a valid email address so we can reply.');
        (o.name.trim() ? form.querySelector('#f-email') : form.querySelector('#f-name')).focus();
        return;
      }
      const endpoint = form.dataset.endpoint;
      if (endpoint) {
        try {
          const r = await fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(o) });
          if (!r.ok) throw new Error(r.status);
          form.reset();
          show('Thank you. Your enquiry has reached us and we will reply within two working days.');
          return;
        } catch (_) { /* fall through to email */ }
      }
      show(`Our online form could not send this. Please email it to <b>${esc(email)}</b>. <button type="button" class="btn ghost" id="copy-enq" style="margin-top:12px">Copy my enquiry</button>`);
      document.getElementById('copy-enq')?.addEventListener('click', async (e) => {
        try { await navigator.clipboard.writeText(asText(o)); e.target.textContent = 'Copied'; }
        catch (_) { e.target.textContent = 'Copy not available here'; }
      });
    });
  }
}
