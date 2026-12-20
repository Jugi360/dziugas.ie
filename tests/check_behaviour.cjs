/* Simulated browser behavior. No network, email submissions, private data or deployment. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'js/site.js'), 'utf8');
const worker = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');

async function formTest(response, expectAccepted) {
  let onSubmit, reset = false, calls = 0;
  const message = { className: '', innerHTML: '', scrollIntoView() {} };
  const button = { disabled: false, innerHTML: 'Submit' };
  const form = {
    dataset: { form: 'msg', to: 'recipient@example.invalid' },
    querySelector(s) { return s === '.form-msg' ? message : s === '[type=submit]' ? button : null; },
    querySelectorAll() { return []; },
    addEventListener(name, fn) { if (name === 'submit') onSubmit = fn; },
    reset() { reset = true; }
  };
  class FormDataMock { forEach(fn) { fn('test@example.invalid', 'email'); fn('Synthetic test only', 'message'); } }
  const doc = {
    querySelector() { return null; },
    querySelectorAll(s) { return s === 'form[data-form]' ? [form] : []; }
  };
  vm.runInNewContext(source, {
    document: doc, navigator: {}, window: {}, FormData: FormDataMock, AbortController,
    setTimeout, clearTimeout, fetch: async (url, opts) => {
      calls++; assert.equal(opts.method, 'POST');
      assert.ok(url.startsWith('https://formsubmit.co/ajax/'));
      return response;
    }
  });
  assert.equal(form.noValidate, true);
  await onSubmit({ preventDefault() {} });
  assert.equal(calls, 1);
  assert.equal(reset, expectAccepted);
  assert.equal(button.disabled, false);
  assert.equal(message.className, expectAccepted ? 'form-msg ok' : 'form-msg bad');
  if (!expectAccepted) assert.match(message.innerHTML, /mailto:/);
}

async function workerTest() {
  const handlers = {}, store = new Map(), deleted = [];
  let networkMode = 'ok', cacheWrites = 0;
  const scope = 'https://dziugas.ie/';
  const fakeCache = {
    async put(req, response) { cacheWrites++; store.set(req.url, response); },
    async match(req) { return store.get(req.url); }
  };
  const context = {
    self: {
      registration: { scope },
      addEventListener(event, handler) { handlers[event] = handler; },
      clients: { async claim() {} }
    },
    URL, Request, Headers,
    caches: {
      async open() { if (networkMode === 'storage-error') throw Error('unavailable cache'); return fakeCache; },
      async keys() { return ['dziugas-ie-public:' + scope + ':v0', 'different-app-cache']; },
      async delete(key) { deleted.push(key); }
    },
    async fetch(req) {
      assert.equal(req.credentials, 'omit');
      if (networkMode === 'offline') throw Error('offline');
      const response = {
        url: req.url, ok: true, type: 'basic', redirected: false,
        headers: new Headers(networkMode === 'no-store' ? { 'Cache-Control': 'private, no-store' } : {}),
        clone() { return this; }
      };
      return response;
    }
  };
  vm.runInNewContext(worker, context);
  async function fetchThrough(url, options = {}) {
    let promised;
    handlers.fetch({ request: new Request(url, options), respondWith(p) { promised = p; } });
    return promised;
  }
  assert.equal(await fetchThrough(scope + 'contact.html', { method: 'POST' }), undefined);
  assert.equal(await fetchThrough('https://formsubmit.co/ajax/example.invalid', { method: 'POST' }), undefined);
  assert.equal(await fetchThrough('https://example.invalid/anything'), undefined);
  assert.equal(await fetchThrough(scope + 'api/client-data'), undefined);
  assert.equal(await fetchThrough(scope + 'index.html?private=1'), undefined);
  assert.equal(await fetchThrough(scope + 'index.html', {headers: {'Authorization': 'test'}}), undefined);
  assert.ok(await fetchThrough(scope + 'index.html'));
  assert.equal(cacheWrites, 1);
  networkMode = 'offline';
  assert.ok(await fetchThrough(scope + 'index.html'));
  networkMode = 'no-store';
  assert.ok(await fetchThrough(scope + 'privacy.html'));
  assert.equal(cacheWrites, 1);
  networkMode = 'storage-error';
  assert.ok(await fetchThrough(scope + 'privacy.html'));
  networkMode = 'ok';
  let activation;
  handlers.activate({ waitUntil(p) { activation = p; } });
  await activation;
  assert.deepEqual(deleted, ['dziugas-ie-public:' + scope + ':v0']);
}
(async () => {
  await formTest({ ok: true, json: async () => ({ success: true }) }, true);
  await formTest({ ok: true, json: async () => ({ success: 'true' }) }, true);
  await formTest({ ok: true, json: async () => ({}) }, false);
  await formTest({ ok: true, json: async () => ({success: 'false'}) }, false);
  await formTest({ ok: false, json: async () => ({success: true}) }, false);
  await formTest({ ok: true, json: async () => { throw Error('Invalid JSON'); } }, false);
  await workerTest();
  console.log('OK: 6 simulated form response cases, POST/third-party/API/auth/query exclusions, network-first/offline fallback, no-store handling and scoped cache cleanup.');
})().catch(err => { console.error(err); process.exitCode = 1; });
