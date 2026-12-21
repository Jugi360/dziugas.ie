// dziugas.ie — menu, gentle reveal animations, contact tabs, forms and reviews.
{
  // ---------- Reviews: add REAL client reviews here (with their permission). The section stays hidden while this is empty. ----------
  // Example: { text: "Our enquiries doubled…", name: "Mary", role: "Practice manager, Meath", stars: 5 }
  const REVIEWS = [];

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  // The public portfolio can be installed from a supported secure browser.
  // This is NOT a client-account app or authentication mechanism.
  if ('serviceWorker' in navigator && window.isSecureContext && document.currentScript?.src) {
    navigator.serviceWorker.register(new URL('../sw.js', document.currentScript.src)).catch(() => {
      // The public website still works normally if installation is unavailable.
    });
  }
  const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  // menu (phones)
  const btn = $('.menu-btn'), nav = $('#nav');
  if (btn && nav) {
    const set = (open) => { nav.classList.toggle('open', open); btn.setAttribute('aria-expanded', String(open)); };
    btn.addEventListener('click', () => set(!nav.classList.contains('open')));
    nav.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') set(false); });
  }

  // reveal on scroll
  const items = $$('.reveal');
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -8% 0px' });
    items.forEach((el) => io.observe(el));
    document.documentElement.classList.add('reveal-enabled');
  } else items.forEach((el) => el.classList.add('in'));

  // reviews
  const box = $('[data-reviews]');
  if (box && REVIEWS.length) {
    box.innerHTML = REVIEWS.map((r) => `<figure class="review"><div class="stars" aria-label="${r.stars || 5} out of 5">${'★'.repeat(r.stars || 5)}</div>
      <blockquote>“${esc(r.text)}”</blockquote><cite>${esc(r.name)}<small>${esc(r.role || '')}</small></cite></figure>`).join('');
    $$('#reviews').forEach((s) => { s.hidden = false; });
  }

  // contact tabs (#call opens the booking form, #message the message form)
  const tabs = $$('[data-tab]');
  const show = (name) => {
    tabs.forEach((t) => {
      const on = t.dataset.tab === name;
      t.setAttribute('aria-selected', String(on));
      t.tabIndex = on ? 0 : -1;
      const panel = document.getElementById(t.getAttribute('aria-controls'));
      if (panel) panel.hidden = !on;
    });
  };
  if (tabs.length) {
    const selectTab = (tab) => {
      show(tab.dataset.tab);
      history.replaceState(null, '', tab.dataset.tab === 'msg' ? '#message' : '#call');
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => selectTab(t));
      t.addEventListener('keydown', (event) => {
        let next;
        if (event.key === 'ArrowLeft') next = (i - 1 + tabs.length) % tabs.length;
        else if (event.key === 'ArrowRight') next = (i + 1) % tabs.length;
        else if (event.key === 'Home') next = 0;
        else if (event.key === 'End') next = tabs.length - 1;
        else return;
        event.preventDefault();
        selectTab(tabs[next]); tabs[next].focus();
      });
    });
    const fromHash = () => show(location.hash === '#message' ? 'msg' : 'call');
    fromHash(); addEventListener('hashchange', fromHash);
  }

  // Send the enquiry straight to Dziugas's inbox (Web3Forms). If that fails, offer an email draft instead.
  $$('form[data-form]').forEach((form) => {
    const msg = $('.form-msg', form);
    const btn = $('button[type="submit"]', form);
    const say = (cls, html) => { msg.className = 'form-msg ' + cls; msg.innerHTML = html; msg.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); };
    form.noValidate = true; // Custom validation with accessible feedback.
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      if ($('[name="_honey"]', form)?.value) return; // a bot filled the hidden box
      const bad = $$('[required]', form).find((el) => (el.type === 'checkbox' ? !el.checked : !el.value.trim()) || (el.type === 'email' && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(el.value.trim())));
      if (bad) {
        const label = bad.type === 'checkbox' ? 'Please tick the box to agree to the privacy notice.' : `Please fill in “${(bad.labels?.[0]?.textContent || 'this field').replace(/\(.*\)/, '').trim()}”${bad.type === 'email' ? ' with a valid email' : ''}.`;
        say('bad', esc(label)); bad.focus(); return;
      }
      const data = Object.create(null);
      new FormData(form).forEach((v, k) => { if (k === '_honey' || k === 'consent') return; data[k] = data[k] ? data[k] + ', ' + v : v; });
      const fallback = () => {
        const body = Object.entries(data).filter(([k]) => !['access_key', 'subject', 'from_name'].includes(k)).map(([k, v]) => `${k}: ${v}`).join('\n');
        return `mailto:${form.dataset.to}?subject=${encodeURIComponent(data.subject || 'Enquiry from dziugas.ie')}&body=${encodeURIComponent(body)}`;
      };
      // A tidy, readable email: clear subject, labelled fields in a sensible order, nothing internal.
      const isCall = form.dataset.form === 'call';
      const who = [data.name, data.business].filter(Boolean).join(' · ');
      const payload = {
        access_key: data.access_key,
        subject: `${isCall ? '📞 Call request' : '✉️ New enquiry'}: ${who || 'dziugas.ie'}`,
        from_name: 'dziugas.ie website',
        replyto: data.email || undefined,
        botcheck: '',
        'Request': isCall ? 'Free 20-minute call' : 'Message from the website',
        'Name': data.name,
        'Business / clinic': data.business || '—',
        ...(isCall ? { 'Phone': data.phone, 'Best days': data.days || 'Any', 'Best time': data.time || 'Any' } : { 'Website': data.website || '—', 'Interested in': data.interest }),
        'Email': data.email,
        'Message': data.message || '—',
        'Sent': new Date().toLocaleString('en-IE', { dateStyle: 'full', timeStyle: 'short', timeZone: 'Europe/Dublin' }),
        'Reply': 'Just hit Reply to answer them directly.',
      };
      const label = btn ? btn.innerHTML : '';
      if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
      try {
        const res = await fetch(form.action, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(payload) });
        const out = await res.json().catch(() => ({}));
        if (!res.ok || out.success === false) throw new Error(out.message || 'send failed');
        form.querySelectorAll('input:not([type=hidden]):not([type=radio]):not([type=checkbox]), textarea').forEach((el) => { el.value = ''; });
        form.querySelectorAll('input[type=checkbox]').forEach((el) => { el.checked = false; });
        say('ok', form.dataset.form === 'call'
          ? '<b>Thanks — your call request is in.</b> I’ll ring you at one of the times you picked. If it’s urgent, email me directly.'
          : '<b>Thanks — your message is on its way.</b> I’ll reply by email as soon as I can.');
      } catch (err) {
        say('bad', `Sorry, that didn’t send. <a href="${esc(fallback())}">Send it by email instead</a> — it opens a filled-in email in your email app.`);
      } finally {
        if (btn) { btn.disabled = false; btn.innerHTML = label; }
      }
    });
  });
}
