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

  // forms: sent to the inbox through FormSubmit; if that fails, open the email app with everything filled in
  $$('form[data-form]').forEach((form) => {
    const msg = $('.form-msg', form);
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
      data._template = 'table'; data._captcha = 'false';
      if (data.email) data._replyto = data.email;
      const button = $('[type=submit]', form); const label = button.innerHTML;
      button.disabled = true; button.textContent = 'Sending…';
      const controller = new AbortController();
      const timeout = setTimeout(() => controller.abort(), 15000);
      try {
        const r = await fetch('https://formsubmit.co/ajax/' + encodeURIComponent(form.dataset.to), {
          method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data), signal: controller.signal,
        });
        const j = await r.json();
        if (!r.ok || !(j?.success === true || j?.success === 'true')) throw new Error('Submission was not confirmed');
        form.reset();
        say('ok', form.dataset.form === 'call'
          ? '<b>Thanks — your call request was accepted by the form service.</b><br>I’ll be in touch shortly to confirm a time.'
          : '<b>Thanks — your message was accepted by the form service.</b><br>I usually reply the same working day.');
      } catch (err) {
        const body = Object.entries(data).filter(([k]) => !k.startsWith('_')).map(([k, v]) => `${k}: ${v}`).join('\n');
        const href = `mailto:${form.dataset.to}?subject=${encodeURIComponent(data._subject || 'Enquiry from dziugas.ie')}&body=${encodeURIComponent(body)}`;
        say('bad', `The form service didn’t confirm the request. <a href="${esc(href)}">Send it by email instead</a> (it’s all filled in), or email <b>${esc(form.dataset.to)}</b>.`);
      } finally { clearTimeout(timeout); button.disabled = false; button.innerHTML = label; }
    });
  });
}
