# v0.8.12 / Paired publication figures

Rebuilt with `python build_public.py`. `python test_figures.py` passed at 1440, 1200, 1024, 801, 800, 390 and 320 CSS px, checking equal widths, paired/stacked positioning, loaded SVG images, no horizontal overflow or JavaScript page errors. Both figure SVGs rendered with CairoSVG; desktop capture visually reviewed. `python -m unittest test_local test_history` (16 passed) and `python test_public.py` (passed, including 339-day replay and cash conservation). Values and market rules unchanged. No new Dia, live Meta API, PDF print or Pages deployment validation.

# v0.8.11 / Editorial proportions and differentiated example

Rebuilt the public site and ran `python -m unittest test_local test_history` (16 passed), `python test_public.py` (passed), and `python capture_public090.py` (passed). The routed Chromium replay gives 339 dated valuations, 2,590.64 SC ending capital on 2,500 SC initial allocation, nine closing orders (six profitable), 9 SC burned and exact cash/reserve/burn conservation. Holdings: 58 Field (122.96 SC, +43.48 unrealised), 5 Signal (3.55 SC, -2.13 unrealised), 23 Moss (31.51 SC, +3.17 unrealised). Execution-day counts 7/6/6; gaps are intentionally not filled. Publication counts 97/78/38. Both publication SVGs were rendered with CairoSVG and visually inspected; Fig. C uses three explicit arcs. The public example is synthetic, not historical Instagram data. No new live API, Dia, PDF print-layout or GitHub deployment validation.

# v0.8.10 / 2026 example

Executed `python -m unittest test_local test_history` (16 passed) and `python test_public.py` (passed). Additional routed Chromium checks verified 339 dated observations on each of the three listed example instruments, 33/28/21 execution days, 97/108/119 scripted publications, all four graph tabs, and horizontal overflow at 320/390/768/1200/1440 CSS px. The example starts at 2,500.00 SC, ends at 2,561.06 SC, has 3 holdings and 27 scored closing orders (96.3% win rate), burns 9.00 SC, and preserves cash + reserve + burned credits. All values are model outcomes from authored synthetic inputs; no real historical prices or participant results.

Fig. A and Fig. C are SVG source assets in `docs/` and `site/docs/`; the supplied transparent device frame is composited above the clipped interface. Both SVGs rendered with CairoSVG and were visually inspected. Fig. C uses the same calculated history and holdings as the example. PDF generation and responsive web operation have regression coverage; PDF typography and printed charts were not separately visually reviewed in this revision. The live adapter/extension, OAuth, Dia, actual GitHub Pages deployment and new Instagram observations are not verified.

# v0.8.9 / One-week public example

Re-executed `python -m unittest test_local test_history` (16 tests, passed), `python test_terminal.py` (passed, mocked storage/API), `python test_public.py` (passed), and `python capture_public089.py` (passed). Public Chromium route-based tests verify arbitrary integer count 1,234, invalid blank/fractional/negative counts, listing consent, custom and sample wallet isolation, and no unexpected network requests. The seven-day example starts with 2,500 SC and ends with 2,508.49 SC in the deterministic scenario, three holdings, six scored closing orders, 29 logged actions including dividends, 9.00 SC burned, eight distinct dates, and conservation of cash + reserve + burned credits (12,500 SC). SIS is 64/100 for the scripted case. The SRI full-score 21-day history gate is unchanged. Values are fictional model outcomes, not empirical findings. Chart timestamps use scheduled intraday observations and orders; no fabricated entries are added directly to the ledger.

Reviewed actual public Portfolio, Feed, membership and Introduction renders and the laptop composition. Horizontal page overflow was checked at 320, 390, 768, 1,200 and 1,440 CSS px; all eight SVGs checked for text outside their viewBoxes, and flowchart arrow tips adjusted to clear their destination boxes. The select chevron is inset with reserved text padding. This is not a pixel-perfect audit across all browsers. The laptop figure is a labelled schematic, with the artist-supplied API snapshot (5,270 followers, 748 following, 81 posts) and a synthetic replay of the portfolio. It is not an actual Dia screenshot, historic Instagram series or evidence of new Meta access. The historical integration capture is retained privately. No token or personal ledger included.

The public site was tested with offline routed Chromium DOM; direct file navigation and deployed Pages not confirmed. Connected backend and extension code stay at v0.8.6, with shared CSS and research figure refinements only. No live Meta or new Dia test; public OAuth, shared market and Chrome Web Store approval remain future work. No GitHub deployment performed.

# v0.8.8 / Public demo refinement

Re-executed `python test_public.py` and `python -m unittest test_local test_history` (16 tests passed). Chromium offline route tests cover custom handles, two independently allocated wallets in one tab, a separate mobile scenario, five unique post assets, distinct avatar, no unexpected external requests, IPO, buy/sell, scenario, conservation, Amplify, K-line, Feed and PDF. 390px horizontal overflow check passed. Direct file:// navigation was blocked by the execution environment (ERR_BLOCKED_BY_ADMINISTRATOR); offline routed DOM tests passed, but local direct-open and deployed Pages require real-browser review. Reserved catalogue handle rejection passed. The connected v0.8.6 source and extension are unchanged. Captures: offline DOM rendering; specimen catalogue is an authored contact sheet of the exact generated SVGs. No new real Instagram queries or Dia installation test, GitHub deployment remains pending.

# v0.8.7 / Public demo validation

Public build generated by `python build_public.py`. `python test_public.py` exercises the actual generated HTML in Chromium via set_content; the environment blocks direct navigation to HTTP/HTTPS, so this is not a deployed Pages integration test. Fixtures are synthetic. Verified membership, two starting allocations, consented listing, private and pre-IPO restrictions, buy/sell, simulated fill candles, scenario changes, conservation, Amplify budget, feed, PDF generation, public-page isolation and fresh-tab reset. No external requests were observed by the test harness. 390px viewport checked. The local connected code remains v0.8.6 and is tested separately. No live Meta or new Dia test and no GitHub deployment performed.

# v0.8.6 validation

- `python -m unittest test_local test_history`: 16 passed.
- `python test_terminal.py`: passed. Rechecked local session/consent, account isolation, previous wallet retention, trade settlement, Amplify accounting, Feed and Portfolio, IPO replay, and responsive checks at 300/340/380 and 390/768/1200 CSS px. Added checks for About metadata and the explicit current exposure limitation. Browser storage, lock and API responses are mocked.
- Public masthead and Fig. 03 rendered in Chromium at 2x; inspected screenshots and corrected the opening-label collision. Public image captures regenerated; see `docs/capture-manifest.json`. Direct browser file navigation blocked by environment; capture uses set_content with empty mock storage. No real account data or token.
- Fig. 03 uses the existing pricing equation with a reproducible 16-step authored scenario (CSV), not observed historical prices. No change to ledger, pricing, consent, allocation, PDF design or ranking logic. In particular, Amplify still only records allocations; future recommendation slots are not implemented.
- Actual Dia, live Meta and public OAuth remain unverified/unimplemented.

## Earlier validation

# v0.8.5 validation

- 16 HTTP adapter and history tests; allowlist includes all eight SVGs.
- Chromium synthetic DOM/model regression suite: membership, account isolation, trading, SC conservation, Feed filtering, chart, IPO replay and PDF byte generation; responsive checks at 300/340/380 and 390/768/1200 CSS px.
- Public About visual review, all eight rendered SVGs, portfolio screenshot, figure text bounds and source-link checks. Public captures refreshed at 2× with 72 CSS px margins.
- Wallet keys, session protocol and valuation rules unchanged. Portfolio chart changes affect display only. PDF templates unchanged.
- Actual Dia extension, Meta API, public OAuth and participant research remain unverified/not implemented as applicable.

## Earlier validation

# v0.8.4 validation

## Executed for this build

- `python -m unittest test_local test_history`: 16 tests passed, including all earlier API and session checks and seven allowlisted public vector figure URLs (with path traversal rejection).
- `python test_terminal.py`: passed in Chromium. Existing consent, account separation, original wallet preservation, IPO replay, buy/sell, Amplify, SC conservation, 2026 paging, risk thresholds, PDF byte generation, and chart interactions retested. New checks: Feed automatically retrieves synthetic publications on entry, filters in place, has no redirect-to-market buttons, original Instagram link is present, and the reader cannot mutate balances. Exchange shows directory and separate account metrics without duplicated posts. All five website spaces checked at 390, 768 and 1200 CSS px; terminal checked at 300, 340 and 380 CSS px. About contains seven figures, five references and mobile alternatives. Browser storage, writer lock and Graph responses are mocked; the separate HTTP tests use an actual loopback server.
- Node syntax checks on both inline scripts and both extension JS files passed. Python server compiled.
- Rendered and visually checked desktop Introduction, Feed, Exchange, Portfolio and all seven research figures; corrected chart scaling, axis labels, duplicate account chrome, search order and diagram arrows after first review. Public documentation captures at 2x with 72 CSS px padding; see `docs/capture-manifest.json`.
- Existing PDF templates, account-scoped wallet keys, v0.8.3 consent/session protocol and listing-seen keys retained. No migration of actual user data performed. No new historical values fabricated. The revised time-proportional web chart is not a redesign of the existing PDF chart.

## Release gates still open

Actual Dia installation, cross-context storage/lock sharing, live Meta credentials and API returns, public OAuth, shared multi-user backend, publication permissions and Chrome Web Store review remain unverified or unimplemented. This remains a local research preview. No claim of institutional endorsement or participant study results.

## Earlier validation

# v0.8.3 validation

## Executed in this build

- `python -m unittest test_local test_history`: 15 tests passed, including process-session grant validation, missing/invalid grant rejection, cross-site rejection, and all previous Graph/history tests.
- `python test_terminal.py`: passed using Chromium with synthetic API responses, simulated storage sharing and mocked writer locks. Checks public landing with no identity requests, explicit agreement, wrong username rejection, web-first and terminal-first local session restoration, logout event handling, expired process token, separate wallets for two configured accounts, retained original allocation, no duplicate identity/portfolio chart, five visible navigation items, unique page titles, public About with two vector figures and four references, 390px public layout, IPO overlay and replay, existing trades and SC conservation, history and narrow-width regressions, PDF generation.
- The test caught an inherited narrow-layout CSS selector hiding merged profile actions. Selector corrected; regression rerun passed.
- Actual browser navigation to localhost was attempted and blocked by `ERR_BLOCKED_BY_ADMINISTRATOR`. The mock browser tests are not an actual Dia extension, Web Locks or cross-context storage integration test. The HTTP unit tests do use a real loopback test server.
- Public Introduction, About and IPO fixture screenshots were rendered locally; no real Instagram accounts were used in these captures.

## Manual acceptance / release gate

1. Back up existing ledger; stop old server. Open v0.8.3 with the same configured account and browser profile. Introduction and About must be accessible without account display.
2. Enter the experience and accept the updated terms once. Open the side panel; it must reuse the same verified account and balance without another allocation. Repeat in reverse with a separate test browser profile. If either surface asks to reallocate, stop and check browser storage isolation. Do not use older versions concurrently.
3. Switch to Portfolio; confirm identity, existing positions, capital history and listing certificate in one space. Replay listing celebration; it must not alter the saved listing date or balance. Navigate to About; no wallet figures should be visible.
4. Sign out from either surface; the other must lock. A restarted server must require verification. Test another operator only with their own authorised configuration and separate wallet; do not share credentials.
5. Check consented buy/sell, watchlist, 2026 history, PDF download, narrow terminal, and actual Dia storage/lock sharing. These are required before declaring a public release candidate.

This remains a single-operator, loopback-only preview. No public OAuth, account-independent hosted service, server-authoritative multi-user ledger, Chrome Web Store review or participant study has been completed. GitHub source publication is not equivalent to public platform access.

## Previous validation records

# v0.8.2 validation

Executed in the build environment:

- `python -m unittest test_local test_history`: 13 tests passed, including missing and mismatched identity username rejection.
- `python test_terminal.py`: passed in Chromium with synthetic accounts, mocked fetch, storage and writer locks. Public landing and About make zero API requests; existing-wallet startup also makes zero API requests. Wrong typed username cannot activate or create a wallet. Correct explicit entry restores balances and holdings. Research and About hide private account UI after activation. Earlier trade, conservation, Amplify, watchlist, private-account, history and PDF regressions also passed.
- PDF generated by the runtime `ipoPDF()` function and visually inspected after Poppler rendering. The redesigned seal is vector geometry and embedded standard-font text, with 24 pt clearance below it before the horizontal rule. Specimen uses synthetic account data only.

Not yet tested: live Meta API with actual credentials, real Dia extension installation and cross-context storage behaviour, public OAuth, multi-user backend, public store review. The local username check matches the configured API identity and is not a replacement for authentication. Keep the server loopback-only.

## Earlier validation record

# Validation / v0.8.1

Local alpha. This is not a public or multi-user release. No real credentials or platform content included in the fixture tests.

## Reproduce

- `python3 -m unittest test_local test_history` (12 synthetic API/HTTP/2026 paging checks).
- `python3 test_terminal.py` (requires Playwright and Chromium; use `CHROMIUM` environment variable if necessary). The browser harness substitutes an in-memory store, Web Locks and API fixtures; it is not a real extension installation or real cross-origin storage test.
- `node --check extension/panel.js` and `node --check extension/worker.js`; the CI workflow extracts and checks inline scripts.

The v0.8 harness checks: agreement required; consent optional; first eligible identity celebration; initial SC allocation only once; legacy observer preserved; old connected ledger migration without reallocation; watch/unwatch preserves positions; buy/sell and Amplify settlement and SC conservation; self trade blocked; explicit private status blocks buys; sub-threshold accounts have no order ticket; missing history returns no full SRI; qualifying synthetic longitudinal samples produce a score; historical post dispersion remains preliminary; 2026 paging deduplication; OHLC from simulated fills; 300/340/380px market widths; allocation segment hover; capital series and simplified profile; PDF byte stream from an actual fixture buy; read-only report feed loading and ledger protection. The v0.8.1 harness additionally checks website-first membership, transfer of the existing wallet to a mocked terminal, no second allocation, 44 confetti elements, and actual generation of all three PDF formats. Rendered sample pages were visually inspected with Poppler. The browser storage and lock are mocked; real Dia synchronization remains unverified.

## Manual acceptance on Dia

1. Export the current ledger before changing versions. Stop old server; start v0.8.1 at the same loopback origin, with the same browser profile and authorised Instagram identity. Reload extension from the new folder. If prompted to allocate SC again despite an existing wallet, stop and verify storage before accepting.
2. Accept terms if not already accepted. An old wallet should retain balance, shares, original activation date, and observation history. Listing is a separate choice. An existing third-party paper instrument may require renewed explicit public-status and consent confirmation before new purchases; existing holdings remain recorded.
3. Remove/re-add watched account; check retained holdings and history. Test a consented public profile and a below-threshold profile. An unavailable account must not be classified as private merely because its API query fails. Use explicit private declaration if known. No real platform actions should occur.
4. Verify buy/sell, receipt download and tooltip, portfolio history, personal capital report, and Feed in the full research site. Check same wallet across side panel and report tabs. Use 2026 Activity for available post history; actual historical follower growth remains limited to saved observations. Check narrow side panel, footer and real profile images.

## Limits

Actual Dia v0.8.1 extension installation, storage sharing, file-download behavior and live API retrieval have not been verified here. Meta App Review, Chrome Web Store review, production authentication, central ledger, multi-user synchronization, private-account verification and data-use review are not implemented/approved. API only supports eligible authorised accounts; explicit third-party public-status/consent attestation is not an automated proof. All scores and market rules are unvalidated experimental parameters. Full historical market/follower series are not available retroactively. About wording follows the available local series guideline and Bopomofo README; exact published About copy/CSS from the two prior sites could not be retrieved. No claim of pixel-identical layout.
