# dziugas.ie

Plain HTML/CSS/JS website, hosted free on GitHub Pages at dziugas.ie.

- Edit text in `build.py`, then run `SITE_EMAIL=you@example.com python3 build.py` (sets the contact email everywhere).
- Add real client reviews (with permission) to the `REVIEWS` list at the top of `js/site.js` — the Reviews section appears by itself.
- Your photo: add `assets/img/dziugas.jpg` and follow the note in about.html.
- Forms go through FormSubmit to your inbox. The very first form sent from the live site triggers an activation email — click it once.

## Going live
1. GitHub: new public repo `Jugi360/dziugas.ie` → upload everything in this folder (the `CNAME` file must be included).
   Don't use a repo called `jugi360.github.io` — a custom domain there would move Shelfie's address too.
2. Repo → Settings → Pages → Deploy from branch → main / root. Custom domain: `dziugas.ie`.
3. Blacknight → Domains → dziugas.ie → DNS: add
   - A  @  185.199.108.153
   - A  @  185.199.109.153
   - A  @  185.199.110.153
   - A  @  185.199.111.153
   - CNAME  www  jugi360.github.io
   (delete any existing A record for @ that Blacknight added as a "parking" page)
4. Wait for GitHub to show the DNS check as successful, then tick **Enforce HTTPS**.
