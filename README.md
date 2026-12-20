# dziugas.ie — static public marketing website

The existing plain HTML/CSS/JS design remains intact. No client data or credentials belong in this public repository. The public website and the private client application are separate.

## Local development (no deployment)

- Edit page content in `build.py`, then run `python3 build.py` from the repository root (Python 3.12+).
- To prepare a confirmed contact inbox, use `SITE_EMAIL=your-confirmed-address@example.com python3 build.py`. The current default `hello@dziugas.ie` is a placeholder until the mailbox is confirmed.
- The build does **not** create or change a custom domain unless `SITE_ENABLE_CNAME=1` is explicitly supplied. Do not enable that option or GitHub Pages while registration is pending.
- Preview from the repository root: `python3 -m http.server 8000`. Open http://localhost:8000. Do not submit a real contact form during local tests.
- Run `python3 tests/check_site.py` and `node tests/check_behaviour.cjs` to validate the local files and simulated form/cache behaviour.
- Add real client reviews (with permission) to the `REVIEWS` list at the top of `js/site.js`. The Reviews section remains hidden until there are reviews.
- Your photo: add `assets/img/dziugas.jpg` and follow the note in about.html.
- `manifest.webmanifest`, the site logo icons and a scoped service worker prepare the **public portfolio** for optional home-screen installation from supported browsers. Network-first public static resources only are cached; contact submissions, third-party resources and unlisted paths are never intercepted. Installation still requires verification on the intended HTTPS host and device. Bump the service worker cache version if public assets change.

## Launch checklist — wait until domain registration is complete

- [ ] Verify rights to use the domain and that registration and DNS access are active.
- [ ] Confirm the real contact inbox, rebuild using it, and verify that the displayed email and form recipient match.
- [ ] Review the existing case study statements against real campaign evidence. Publish only supported outcomes with any required client permission. Verify privacy/processors, business status and support expectations as actually operated.
- [ ] Verify that separate private client portal authentication, tenant isolation, reporting, chat, alerts, install flow and notification delivery work on test accounts. The public portal page currently shows example screenshots and **is not a sign-in or live client app**. Do not add a real client link or expose client records until these checks pass. Use only a verified public URL for each app; never put access tokens in links or the public repository.
- [ ] When ready to publish, review/merge the approved launch branch. Confirm the GitHub project repository `Jugi360/dziugas.ie` (do not switch Shelfie to another address).
- [ ] Only at launch, run `SITE_ENABLE_CNAME=1 SITE_EMAIL=your-confirmed-address@example.com python3 build.py` if using GitHub Pages with the custom domain. Commit the generated `CNAME` and verified pages to the approved publication branch.
- [ ] Configure Pages deployment from that branch / root and add `dziugas.ie` as its custom domain. Verify the currently recommended DNS records with GitHub and Blacknight before editing them. Do not modify DNS or Pages during development.
- [ ] Confirm DNS ownership/check and HTTPS. Verify root and www redirects, 404 handling, navigation, mobile layout, and canonical URLs. Public website installation can be tested using Safari's Add to Home Screen menu or the supported browser's install option; the separate authenticated app needs its own checks.
- [ ] Activate the FormSubmit recipient using the actual first activation email. Submit one benign test of each form, verify receipt in the confirmed inbox, and test the email fallback. An accepted response from FormSubmit is not proof of inbox delivery; review spam safeguards and consider enabling additional protections before launch.
- [ ] Submit the sitemap to Search Console only after launch; verify indexing and monitor enquiries.

No hosting configuration, DNS records, domain purchase, private backend or inbox has been changed by preparing these files.
