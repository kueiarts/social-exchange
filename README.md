# Social Exchange.
### A market for human attention.

**v0.8.12 — Public Research Release · Custom audience + 2026 example**  
Yu-Chien Kuei / KUEIARTS / Xenoesis Lab

[![Version: v0.8.12](https://img.shields.io/badge/version-v0.8.12-777777?style=flat)](VALIDATION.md) [![Code: MIT](https://img.shields.io/badge/code-MIT-777777?style=flat)](LICENSE) [![Research: in progress](https://img.shields.io/badge/research-in%20progress-777777?style=flat)](ROADMAP.md)

**[Launch the public demo ↗](https://kueiarts.github.io/social-exchange/)** · [Preview locally](site/index.html) · [Research framework](#research-framework) · [Run locally](#install-locally-mac-chrome--dia) · [Roadmap](ROADMAP.md)

Social Exchange is a critical design and artistic research prototype exploring how social visibility could become a simulated asset. It uses authorised Instagram Graph API observations as empirical inputs to a counterfactual, non-monetary market. No cash, real securities, ownership of people, or actions on Instagram are involved.

This release separates the public artwork from the connected developer prototype. The public web demonstration uses synthetic profiles, publications and follower observations, accepts a visitor-chosen, unverified handle and requires no account or API token, and creates a temporary simulated wallet in memory. The separate v0.8.6 connected terminal remains available for developers with their own authorised Meta API configuration. Public Instagram authentication, shared infrastructure and Chrome Web Store distribution remain in development. The Pages URL becomes available only after deployment.

## Access & development

| Mode | Access | Data |
| --- | --- | --- |
| Public demo | Browser, no setup | Synthetic profiles; session-local orders |
| Local developer preview | Python, Chromium/Dia, unpacked extension and own API authorisation | Authorised Instagram observations; private local ledger |
| Public extension | In development | Official user authorisation and a shared market, subject to review |

![Illustrative laptop context, artist profile snapshot and scripted portfolio](docs/macbook-context.svg)

*Fig. A / Artist-authorised profile snapshot (5,270 followers, 748 following, 81 posts, 05 December 2026); schematic social profile, original stand-in artwork and computed synthetic portfolio, composed into a laptop mockup. Not a live capture or historical Instagram series.*

[Publication and deployment instructions](PUBLISH.md).

![Rendered public demonstration Introduction, unauthenticated](docs/public-introduction.png)

*Earlier v0.8.9 public masthead, rendered offline; no participant data. See [capture provenance](docs/capture-manifest.json).*

## Public demonstration / Visual practices

![Four original visual practices, with five distinct publications each](docs/specimen-catalogue.png)

*Fig. B / Four fictional visual practices and their original synthetic publications.*

Four fictional creative practices use distinct low-saturation palettes and original geometric marks: Field Notes Studio (structural fields), Signal Archive (signal spectra), Moss Index (cellular aggregates), and Orbit Journal (orbital studies). Their twenty publications and six avatar assets are generated deterministically by `specimen_assets.py`; these are authored specimens, not collected Instagram content or claims about real creators. The private scenario and visitor identity have neutral dedicated avatar marks. The visual design is independent of the market model.

The visitor handle is unverified, used only in the temporary tab and explicitly exported documents. Enter a whole synthetic audience count from 0 to 1,000,000,000; suggested values are 250, 1,000, 2,500 and 10,000; no external profile is retrieved and the selected count is not a claim about the actual account. A different handle receives a distinct demo wallet. Reloading resets all demo state. No real account is presented as listed or affiliated.

### 2026 example

Select **Load 2026 example** on Introduction, then confirm the participation terms. The scripted session uses a separate fictional identity and 2,500 initial SC. The existing trading engine replays 339 dated scenario days (1 January–5 December 2026), buys and sells three fictional instruments, allocates attention and computes dividends, portfolio marks and K-lines. The example is interactive after replay. No historical Instagram data are implied; risk is a model assessment calculated from synthetic observations, not empirical evidence. Example and custom wallets remain separate within the tab.

<table>
<tr>
<td width="50%" valign="top"><img src="docs/example-history.svg" alt="2026 simulated portfolio history and performance" width="100%"><br><em>Fig. C / Portfolio history, calculated from 339 daily valuations.</em></td>
<td width="50%" valign="top"><img src="docs/example-allocation.svg" alt="2026 simulated investment allocation and unrealised profit or loss" width="100%"><br><em>Fig. D / Holdings and allocation from the same example. All outcomes are fictional, not participant results.</em></td>
</tr>
</table>

## Research framework

The figures and implementation notes below refer to the connected v0.8.6 system unless stated otherwise. The v0.8.12 public demo runs the same market calculations on synthetic scenario inputs; it does not claim observed Instagram history.

**Research purpose.** How might financial incentives change the way people value and support one another on social media? Critical design acts through the authored institution: capital allocation, listing, investment and risk turn familiar social behaviours into market choices that can be questioned. The project proposes comparative research on support choices and attention concentration; no participant results are claimed.

![Implemented market decision cycle and hypothetical behavioural feedback loop](docs/platform-loop.svg)

*Fig. 01 / Implemented local conversion cycle; dashed loop is proposed, not an Instagram ranking mechanism.*

![Capital allocation and listing eligibility are distinct decisions](docs/membership-and-listing.svg)

*Fig. 02 / One-time capital formation and consent-based listing. Authored example, not participant data.*

![Illustrative model mark with changing observation inputs and held units](docs/valuation-curve.svg)

*Fig. 03 / An illustrative price path with varying inputs and a neutral-engagement comparison. Not observed Instagram history or a forecast. [Example inputs and computed marks](docs/valuation-example.csv).*

![Three modes of attention and the local allocation budget](docs/attention-feedback.svg)

*Fig. 06 / Follow, Invest and Amplify; the local attention allocation budget.*

The full cited research framework in About contains eight original vector figures: [platform cycle](docs/platform-loop.svg), [membership](docs/membership-and-listing.svg), [valuation](docs/valuation-curve.svg), [settlement](docs/transaction-settlement.svg), [temporal provenance](docs/temporal-provenance.svg), [attention](docs/attention-feedback.svg), [risk and performance](docs/risk-and-performance.svg) and [system boundaries](docs/system-boundaries.svg). The conceptual references and numerical examples are explicitly separated from observed data. No empirical participant findings are claimed.

## Local developer preview / v0.8.6

The following implementation and installation notes describe the connected local prototype, not the public web demo.

### 01 / Membership — visibility becomes capital

The default website is the public Introduction; About includes the research framework, vector figures, references, roadmap and authorship. Feed, Exchange and Portfolio are the experience spaces. Profile is integrated into Portfolio. Public pages make no identity requests and do not display wallet information. To start a new local session, explicitly enter the exact authorised Instagram username and accept the terms. A mismatch is rejected. After acceptance, the website and side panel reuse a browser-local session grant validated against the running server; no second acceptance is needed on the same local origin and shared browser storage. Restarting the server invalidates the grant. Signing out removes the shared grant and closes the active writer; the existing account-scoped wallet is retained. A different identity has a different wallet, not the previous operator’s records. Returning members retain original balances, dates and listing preferences. Listing consent is independent of membership, and eligible listings trigger a celebration with a replay option in Portfolio. The current local implementation is not a secure public multi-user authentication service.

### 02 / Terminal — everyday market participation

Watchlist membership is reversible; removing an account retains historical observations and existing holdings, rather than silently deleting trades. The primary interface is the side panel, with compact market status, direct orders, combined portfolio and identity, and watchlist access. The Research Desk includes a chronological reader of recent public posts from watched accounts, automatically retrieved on entry (with refresh and account filtering); it is not the native Instagram feed. It cannot settle orders.

### 03 / Reader and exchange — separate modes of attention

Feed is a reading space. It retrieves the recent public publications of watched accounts on entry and allows filtering without leaving the reader. The profile and post links open Instagram itself. Exchange is a directory and account-analysis space, with search first, followed by the observed market directory and selected account metrics, eligibility, reference history and simulated fills. The browser terminal remains the only trading writer. Publication images and data are not bundled with the repository.

### 04 / Risk and records — quantifying uncertainty

SRI: experimental daily log-growth standard deviation × 10,000, capped at 100, requiring at least seven observed dates over 21 days in the latest observed 30-day window. Low <25, moderate 25–59, high ≥60. The current-count dispersion (coefficient of variation) of at least ten returned 2026 posts is preliminary only. Historical post age and format confound comparison. SIS: clamp(round(50 + clamp(2 × return percent, -30, 30) + 40 × (win rate - 0.5)), 0, 100); requires five closing orders with recorded realised P/L and seven saved portfolio valuations. Earlier transactions without recorded P/L remain unscored. These uncalibrated measures describe the model, not the worth of people or future returns.

Portfolio series begins with actual v0.8 observations. The web chart now places observations on a time-proportional axis, labels SC values and shows date/time at intraday scale. Interactive allocation segments expose handles, position values and P/L. Downloadable vector PDFs include transaction receipts (risk and score at execution, if available), a landscape IPO certificate, and paginated capital reports with a valuation series, allocation ring, risk exposure and position details. The risk chart explicitly includes unrated positions. The IPO mark is a generated vector seal with a 24-point gap above the content rule, not an embedded image. Dates are human-readable UTC. JSON remains a separate backup. Older trades show unavailable fields rather than reconstructed scores.

## Two interfaces, one local ledger

- **Trading Terminal** — a Manifest V3 side panel for Chromium browsers. Open a professional Instagram profile and the terminal detects only its URL handle. It debounces queries, shows observed metrics and a paper-market reference, supports watchlists, consent-gated Buy/Sell, combined portfolio and identity, and local attention allocation (Amplify).
- **Research Desk** — click Reports or Research in the side-panel header to open the full-size local website. It includes account charts, market directory, holdings, unrealised and realised P/L, dividends, ledger export and methodology. It is read-only for transactions; the side panel is the sole trading writer. First-time membership may be recorded in the website under the same lock.

The same local-origin UI and existing account-scoped browser storage key are reused. The optional remembered search directory is now account-scoped; the previous unscoped directory is left untouched and is not loaded into new sessions. The local username check is not public OAuth or a secure multi-user authentication service. The session grant is a random process-scoped local credential, not the Meta access token. It relies on browser-local storage isolation; sign-out clears it from cooperating pages, and server restart invalidates it. It is not a server-side revocable production session. Never expose the local adapter to other users or networks. Chromium documents an exemption from storage partitioning when an extension embeds an origin for which it has host permission. Actual cross-origin iframe storage sharing and the Web Locks writer lock still require verification in Dia for this build. Do not run earlier writable versions concurrently. If the side panel shows a second allocation despite an existing wallet, stop; do not activate again until shared storage is confirmed.

## Install locally (Mac, Chrome / Dia)

1. Stop the older server (`Ctrl+C` in Terminal). Keep its folder and export the old portfolio ledger before updating. Use the same browser/profile and `http://127.0.0.1:8765/`.
2. Extract this complete source folder. Double-click `Start.command` (Python 3 required; on macOS, curl is used with certificate validation). Review the script before allowing an individual Gatekeeper exception. Or run `python3 server.py` from the folder.
3. Paste your own already-authorised Meta system-user access token into the hidden Terminal prompt, then enter the authorised numeric Instagram account ID and exact username. The ID and username only are saved in ignored `local-settings.json` for next time. The token is not written to disk. Do not paste it into a webpage or GitHub.
4. In the browser's extensions page (`chrome://extensions/`, or Dia's extension manager), remove the old unpacked extension and load this folder's `extension/` using developer mode. Keep the server running. The manifest public key retains the existing unpacked extension ID; it is not a credential.
5. Open Instagram, navigate to a professional account and click the Social Exchange toolbar icon. If a verified local session is already active in the same browser storage, the panel restores it; otherwise type your own authorised username, read and accept the terms, then verify. The panel never inherits a different account’s wallet. A first-time verified member receives the initial allocation; returning members restore their existing balance. Existing v0.6.0 connected ledger should be reused. Verify the username and balance against the Reports page before trading.
6. Add an account to the watchlist to persist observations and start its reference history. Only enable private paper trading with appropriate account consent and data-use permission. Buy/Sell and Amplify execute locally. The Reports and Research buttons open Portfolio and About respectively.

## Compact terminal and 2026 history

- PRE-IPO accounts show eligibility progress and follower observations, not trade quotes. ELIGIBLE accounts require appropriate participation consent and data-use permission before a private instrument can be enabled. LISTED here refers only to an enabled local paper instrument; no actual listing. Existing positions and prior eligibility records are preserved.
- The narrow panel shows a fixed order ticket only for tradable non-self instruments. The Research Desk remains a full-size read-only report. Account balance and ledger storage use the same existing v0.6 identity key.
- The **Followers** tab shows recorded daily closing follower observations. **Reference** candles aggregate the observed normalized follower index (not a market price). **K-Line** candles contain actual local simulated fills only. Missing days are omitted; the first observation or fill may produce a single candle. 2026 range filters records; no fabricated backfill.
- Open **2026 Activity → Load 2026 history** to request older available posts through Business Discovery (or the authorized account media edge). Each click requests at most five pages of 50 posts. Continue with Load more. Dates are publication dates in UTC; likes/comments are counts at retrieval. Only 2026 posts returned so far are counted. Missing months are not verified zero; incomplete paging and API coverage limits may prevent a full-year archive. Repeated cursors stop paging, and 3,000 unique posts / 120 pages per account is a local safety cap. Watched accounts retain minimal records (post ID/date/current aggregate counts) in the local ledger; unwatched histories are session-only. Clear history removes the retained activity records for that account. No historical third-party follower snapshots are provided by this feature.
- Do not distribute captured platform data or ledgers as open-source assets. Confirm appropriate data use before public deployment.

## API configuration

This repository does not provide Meta credentials, a hosted API or Meta app access to other users. It requires the operator's own valid authorisation for the configured professional Instagram account and Business Discovery. The previous local test setup used Unified Login, an assigned Instagram account, and Page-related permissions; exact permissions and app review requirements depend on the current Meta setup. Do not request unrelated messaging or publishing privileges. Ordinary personal accounts, followers/following lists and native feeds are not available through this implementation.

## Research rules

- Initial allocation: 1 SC per observed follower, once per account-scoped browser ledger. No cash value. Local storage is not a tamper-proof multi-user ledger.
- Observed follower index is separate from simulated execution prices. No backfilled/fabricated historic observations or candles. A first observation has a reference of 1.00 SC; own eligible identity can receive a local listing record after separate explicit opt-in; third-party paper instruments require public-status and consent confirmation.
- Provisional eligibility: 1,000 followers; consent-gated private paper instruments, finite 100-unit inventory, no self-trading. Trades are against a local deterministic counterparty, not a real peer order book. Dividend settlement uses observed positive growth subject to reserve and caps.
- Amplify: 3 SC burned for one recorded local attention allocation, at most 20 per UTC day across the wallet. It records a simulated allocation preference; does not change the chronological Feed ranking, real reach, recommendations or Instagram behaviour. A proposed finite recommendation-slot mechanism inside Social Exchange would give attention allocations an experimental visibility effect; it is not implemented. Listing alone does not pay SC to the listed account when someone else buys units. See the attention feedback figure and About. These experimental parameters are not empirically calibrated.
- Reports never settle transactions. The active terminal is the only trading writer and requests an origin-scoped Web Lock; website membership acceptance briefly acquires that same lock. Existing observer and connected wallets remain separate. Clearing local browser data can erase the one-time allocation record; export regularly.

## Privacy and scope

No scraping, no cookie extraction, no messages, follow lists or automatic Instagram interactions. Instagram navigation supplies only the profile URL handle. The local API binds to loopback and keeps tokens in process memory. The embedded UI is permitted only under the extension's origin via frame-ancestors CSP. Do not expose the server to a network. No external analytics. API queries and optional remote profile/media images contact Meta. Watchlist observations and the simulated ledger remain in browser storage unless exported. Do not publish raw account data, images, exports, local settings or secrets. API permission is not permission to republish or list a person. This is a public-source local testing preview, not a public multi-user service; public data use and distribution require separate review and appropriate permissions. No MCL restricted data is used.

## Development and validation

- Runtime: Python 3 standard library; HTML/CSS/JavaScript; Chromium Manifest V3.
- `python3 -m unittest test_local test_history` — 16 synthetic HTTP and Graph/history adapter tests.
- Optional `python3 test_terminal.py` — requires Playwright and Chromium; synthetic DOM/model tests with mocked browser storage and locks. Set `CHROMIUM` to your executable if necessary.
- See `VALIDATION.md` for actual checks and manual acceptance steps. No real credentials are needed for tests.
- API adapter and extension sources are included. No build step or external dependency is required for the runtime.

## Publication and rights

Source code is supplied under MIT (see LICENSE); third-party platform content, data, images, names and marks are excluded from this license. Artistic text/branding and research documentation are not automatically released under the code license. This repository is independent of Instagram and Meta. No endorsement is implied.

## Author

Yu-Chien Kuei (桂語謙) / [KUEIARTS](https://www.kueiarts.com/) / Xenoesis Lab. Independent artistic research. Related projects: [Nipple Color System](https://kueiarts.github.io/nipple-color-system/) and [Bopomofo CAPTCHA](https://kueiarts.github.io/bopomofo-captcha/).
