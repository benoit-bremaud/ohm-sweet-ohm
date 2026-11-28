# Website audit — ohm.benoitbremaud.fr — 2026-11-28

Read-only audit of the deployed site and its source before the total redesign of epic #161 (issue #178): the transport and header hardening is strong, with two gaps (no HTTP to HTTPS redirect, TLS 1.0 and 1.1 still accepted) and one public defect (guides overflow on phones and tablets).

**Scope:** `https://ohm.benoitbremaud.fr` (production, read-only requests) and `apps/web` at `ba9b180` · **Method:** skill `website-audit` (no project overlay exists, so the global defaults apply) · **Host:** Cloudflare Worker with static assets, the zone `benoitbremaud.fr` is also used for mail.

## Verdict

- Strengths: security headers, strict CSP without scripts, no cookies, cached assets, valid HTML.
- Weak points: plain HTTP is served, TLS 1.0 and 1.1 are accepted, guide pages break at 390 and 768 px, the schematic loses contrast in dark mode, and the page has no favicon, `security.txt` or sitemap.
- No critical finding. Severity follows the skill taxonomy (critical, high, medium, low, ok). The label in brackets maps each finding to the project's Must, Should or Nice scale (the schematic contrast is Must because it fails the UI craft floor, as in the UI review).
- Nothing was changed (audit only); the findings are filed as #182-#203.

## Results by dimension

| Dimension | Result | Severity | Evidence |
| --- | --- | --- | --- |
| TLS versions | TLS 1.0 and TLS 1.1 are accepted; TLS 1.2 and 1.3 work. A first probe without `@SECLEVEL=0` failed on the client side (`no protocols available`) and was wrong; re-run with the level lowered, both legacy versions negotiate | medium | `openssl s_client -tls1 -cipher 'DEFAULT:@SECLEVEL=0' -connect ohm.benoitbremaud.fr:443` prints `Protocol: TLSv1`; same with `-tls1_1` prints `TLSv1.1` (re-run 2026-11-28) |
| TLS certificate | Valid, HTTP/3 offered | ok | `CN=benoitbremaud.fr`, issuer Google Trust Services WE1, valid 2026-11-23 to 2027-02-21 |
| HTTP to HTTPS | `http://…/depannage/` answers `200` over plain HTTP; `http://…/` answers `302` to the relative `/depannage/`, which stays on HTTP | medium | `curl -sI http://ohm.benoitbremaud.fr/depannage/` |
| Security headers | HSTS `max-age=31536000; includeSubDomains; preload`; `x-content-type-options: nosniff`; `x-frame-options: DENY`; `referrer-policy: strict-origin-when-cross-origin`; `permissions-policy` (camera, microphone, geolocation off); full CSP on on-demand pages (`default-src 'none'`, `frame-ancestors 'none'`, hashes); prerendered pages carry `frame-ancestors 'none'` in the header and the rest of the CSP in a `<meta>` | ok | `curl -sSI` on `/depannage/`, `/depannage/10_resistance/`, `/zzz` |
| Headers, gaps | No `Cross-Origin-Opener-Policy`; `preload` is declared, preload-list submission not checked; the zone also serves a mail domain, so `includeSubDomains` is a zone-wide commitment | low | same headers |
| Vulnerability disclosure | `/.well-known/security.txt` answers 404 | low | `curl` returns 404 |
| DNS and mail | The site host has no MX, SPF or DMARC of its own; the parent zone has SPF `v=spf1 include:mx.ovh.com -all` and DMARC `p=none` with a report address (monitoring only); no CAA record; DNSSEC not checked | low | `dig MX`, `dig TXT`, `dig TXT _dmarc`, `dig CAA` |
| Privacy and cookies | No `document.cookie`, `localStorage`, `sessionStorage` or `setItem` in `apps/web/src`; no `Set-Cookie` header; fonts self-hosted (`font-src 'self'`); no third-party origin in the source | ok | `grep` of the source, response headers |
| Third-party injection | The W3C validator, fetching the guide and the menu, saw an external script from `static.cloudflareinsights.com` blocked by the CSP; neither `curl` nor Chromium (console: one error, the favicon) showed it | low, unverified | validator messages; Cloudflare Web Analytics setting not readable read-only |
| Performance | `/depannage/` 21 KB (15 KB with Brotli), TTFB 0.10 s on one sample from the audit machine; CSS `immutable` for one year; 3 web fonts with `font-display: swap`; core web vitals not checked (no field data read, Lighthouse not run) | unverified | `curl -w`, `curl -sI` |
| Accessibility and responsive | Guides overflow horizontally at 390 (`scrollWidth` 797 against 375) and 768 (813 against 753); schematic strokes under 3:1 in dark mode; menu links 20 px high; details in `2026-11-28-ui-review-site.md` | high | UI review findings 1, 2, 6 |
| HTML validity | W3C Nu validator on `/depannage/`, a guide and the block page: 0 errors, only informational CSP warnings (inline style in the guide, the external beacon) | ok | `validator.w3.org/nu/?out=json` |
| SEO and metadata | See `2026-11-28-seo-audit.md` | see that report | |
| Secrets | No key, token or credential pattern in `apps/web/src` and `wrangler.jsonc` (the Hyperdrive connection string stays in Cloudflare) | ok | `git grep` for key, secret and token patterns |
| CSP readiness | No `<script>`, `on*=` handler or `target="_blank"` in the Astro sources; Astro hashes its own inline styles | ok | `grep` of `apps/web/src` |
| External links | No `target="_blank"` anywhere in the source, so no `rel="noopener"` is needed; external links exist (the menu's GitHub template and licence, the block source, and guide 10 alone has 14 source links) | ok | `grep` |
| CI guardrails | Local gate (`just gate`: secrets, Trivy, SonarQube, tests) and Dependabot exist; no GitHub Actions by decision; no Lighthouse run, no HTML lint of the output; internal guide links are checked at build (a link leaving `troubleshooting/` fails) | low | `.github/`, `PROJECT_LOG.md` (2026-11 local CI, PR #136) |

## Findings

| # | Severity | Finding | Remediation | Acceptance criteria |
| --- | --- | --- | --- | --- |
| 1 | high (Must) | Guide pages overflow horizontally at 390 and 768 px (public functional defect) | Constrain the grid track of `.prose` (`minmax(0, 1fr)`) and break long URLs | `scrollWidth` equals `clientWidth` on a guide at 390, 768, 1440 |
| 2 | medium (Should) | Plain HTTP is served instead of redirecting to HTTPS | Enable "Always Use HTTPS" on the zone (it applies to every host of `benoitbremaud.fr`: check the other hosts first) | `curl -sI http://…/depannage/` answers `301` to the HTTPS URL |
| 3 | medium (Should) | TLS 1.0 and TLS 1.1 are accepted by production | Set the Cloudflare zone Minimum TLS Version to 1.2; the setting covers every `benoitbremaud.fr` host, so check the other hosts and their clients first | Both `openssl s_client -tls1` and `-tls1_1` with `-cipher 'DEFAULT:@SECLEVEL=0'` fail the handshake |
| 4 | medium (Must) | Schematic strokes (`#840000`, `#006464`) on the dark sheet are about 1.6:1 and 2.4:1 | White mat under the schematic as for guide figures | Measured ratio of 3:1 or more in dark mode |
| 5 | low (Nice) | No `security.txt` | Add `/.well-known/security.txt` (RFC 9116) with a contact and an expiry | The file answers 200 |
| 6 | low (Nice) | No favicon: `/favicon.ico` answers 404 and logs a console error on each first load | Add an icon (issue #33) | No 404 for the icon |
| 7 | low (Nice) | Parent-zone DMARC is `p=none`; no CAA record | Move DMARC to `quarantine` or `reject` once reports are clean; add a CAA record for the certificate authority in use | `dig` shows the new records |
| 8 | low (Nice) | No `Cross-Origin-Opener-Policy` | Add `same-origin` in `middleware.ts` and `public/_headers` | The header is present on both page kinds |
| 9 | low, unverified (Nice) | A Cloudflare Web Analytics beacon appeared in the validator fetch | Read the zone setting in the Cloudflare dashboard; if it is on, decide it with the privacy statement (there is none today) | Setting known and documented in the log |
| 10 | low (Nice) | No Lighthouse or output HTML check in the local gate | Add one lab run on the built pages if the redesign needs a performance budget | A recorded run for mobile and desktop |

## Strengths confirmed

- TLS 1.2 and 1.3 work and the certificate is valid, a long-lived HSTS header, a restrictive CSP with no script, `nosniff`, `DENY`, referrer and permissions policies.
- No cookie, no local storage, no third-party font or script in the source.
- Static assets cached for one year, Brotli served, one request for the page HTML.
- The 404 page is a real `404` with a short cache lifetime.

## Checks

- Run: TLS probes (1.0, 1.1, 1.2, 1.3, the legacy ones re-run with `@SECLEVEL=0`) and certificate dates; `curl -sI` of the menu, a guide, the block page and the 404; HTTP behaviour; `dig` for MX, TXT, DMARC, CAA, NS; `security.txt`, `robots.txt`, `sitemap.xml`, favicon; W3C Nu validator on three pages; source greps (cookies, storage, scripts, `target`, secrets); Playwright render at 390 / 768 / 1440 (UI review report).
- Not run: Lighthouse and field data for the core web vitals; DNSSEC; DKIM (the site sends no mail); preload-list status; Firefox or WebKit; the zone's Cloudflare dashboard settings (read-only constraint); production checks beyond the pages listed.
- Caveat: the block page was reviewed on production because the dev server has no catalogue database (it answers 502); the guide and menu findings come from the dev server at `ba9b180` and from production headers, assuming both run the same build.

## Follow-up

- Findings → issues: W1 #186, W2 #195, W3 #182, W4 #187, W5 #183, W6 #200, W7 #183, W8 #183, W9 #184, W10 #185.
