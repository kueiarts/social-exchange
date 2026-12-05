"""Build static, isolated public demonstration from the local v0.8.6 UI.
No credentials, API proxy, or personal data. Local adapter remains unchanged.
"""
from pathlib import Path
import shutil, json, re
from build_local import compose_local, read_fragment
ROOT=Path(__file__).resolve().parent
SITE=ROOT/'site'; SITE.mkdir(exist_ok=True)
source=compose_local()
# Only public build changes. Keep the local adapter/extension version pinned to 0.8.6.
html=source.replace('0.8.6','0.8.8')
# All wallet reads/writes confined to an ephemeral tab. Never inspect browser's live ledger.
html=html.replace('localStorage','demoStore').replace('fetch(','demoFetch(')
html=html.replace("const terminalMode=window.parent!==window&&new URLSearchParams(location.search).get('panel')==='1';", "const terminalMode=new URLSearchParams(location.search).get('presentation')==='terminal';")
html=html.replace("if(!['http:','https:'].includes(location.protocol)&&location.protocol!=='about:')throw Error('Start your own local API server first. See README.');",'')
html=html.replace('new URL(API,location.origin)','new URL(API,"https://demo.invalid")').replace("new URL('/api/activity-2026',location.origin)","new URL('/api/activity-2026','https://demo.invalid')")
# Public HTML can also be opened directly from an extracted folder.
html=html.replace("if(location.protocol==='file:')throw Error('This file is not connected to the API. Open Start.command and visit http://127.0.0.1:8765/ instead.');",'').replace("Public introduction is available offline. Start your own local server to join.","Public demo available offline. Choose your demo handle to join.")
# No network fetching or native link to a fictional username.
html=html.replace("link=p=>'https://www.instagram.com/'+encodeURIComponent(p.handle)+'/'", "link=p=>'#demo-account'")
html=html.replace('url:/^https:\\/\\/www\\.instagram\\.com\\/(p|reel|tv)\\/[A-Za-z0-9_-]+\\/?$/.test(z.permalink||\'\')?z.permalink:link(p)', "url:'#demo-account'")
# Show operational detail on desktop as well as the compact presentation.
html=html.replace('function renderDetail(){if(!terminalMode){','function renderDetail(){if(false){').replace('if(!terminalMode){$(\'detail\').querySelectorAll(\'#watchone,#followone,#refreshone,.trade\')','if(false){$(\'detail\').querySelectorAll(\'#watchone,#followone,#refreshone,.trade\')')
html=html.replace('async function withWriter(action){if(!navigator.locks)', 'async function withWriter(action){writable=true;action();return;if(!navigator.locks)')
html=html.replace("if(terminalMode)window.parent.postMessage({type:'SE_READY'},EXT);",'')
# Add pre-consented fictional market at first entry. No real consent or account ownership assertion.
html=html.replace("activated=true;restoreDirectory();lockMarket(false);", "activated=true;restoreDirectory();if(!assets().length){for(const [h,f] of Object.entries(DEMO_PROFILES)){if(f.member)continue;const p=normal(demoProfile(h));const a=observe(p);a.watched=!f.private&&f.followers>=1000;a.publicConfirmed=!f.private&&f.followers>=1000;a.paperEnabled=a.publicConfirmed;a.privateDeclared=!!f.private;}save();}lockMarket(false);")
# Replace public and runtime wording, preserving the exact research methods and real-mode caveats.
replacements={
 'Your authorised Instagram username':'Your demo handle',
 'Every observed follower at entry becomes one Social Credit (SC)':'Every fictional follower selected at entry becomes one Social Credit (SC)',
 'Only consenting public professional accounts with at least 1,000 observed followers may be listed in the simulation. A private account is ineligible. A failed lookup does not establish that an account is private.':'In this demonstration, a public scenario with at least 1,000 fictional followers can be listed only when you choose simulated listing. This does not verify or list a real Instagram account. Private scenarios cannot be listed.',
 'Use your own professional account configured through Start.command. Typing a handle does not verify account ownership. This preview requires your own authorised Meta API connection; public Instagram sign-in is not yet available.':'Use any handle, including your usual IG username, or a pseudonym. No Instagram lookup or verification occurs. Your handle stays in this temporary tab and in any documents you choose to export. Choose a fictional audience size below.',
 'Verify account &amp; enter Social Exchange':'Enter the demonstration',
 'My Instagram profile is public, and I consent to its simulated listing when eligible.':'I choose simulated listing for my fictional public profile when eligible.',
 'Public profile counts and post metrics are retrieved through the authorised Instagram API, and observations, preferences and trades are stored in this browser.':'This public demonstration uses a self-chosen handle and invented market profiles, metrics and publications. Transactions are calculated in this tab and discarded when it closes or reloads; exports remain yours.',
 'Instagram API verified':'Self-chosen demo identity', 'API verified':'Self-chosen demo identity',
 'Checking the authorised Instagram account…':'Preparing your demo identity…', 'Use Start.command to connect. No credentials in this page.':'Demo only. No Instagram connection.',
 'Verifying your authorised account…':'Preparing your demo identity…',
 'READ-ONLY REPORTS':'DEMO', 'RESEARCH DESK / Read-only reports. Trade in the extension side panel.':'PUBLIC DEMO / Trade here with fictional profiles and simulated SC. No Instagram access.',
 'Enter the experience ↗':'Launch public demo ↗',
 'Public Research Preview / v0.8.8. Explore the research without an account. To join the local experience, read the terms and connect your own authorised professional account. One-click Instagram login and public extension distribution are in development.':'Public Research Release / v0.8.8. The web demo is free to explore, with visitor-chosen handles, synthetic metrics and no sign-in. The separate local extension preview uses your own authorised Instagram API. Public Instagram sign-in and store distribution remain in development.',
 'Read recent public posts from watched accounts in chronological order; open the original post on Instagram.':'Read fictional posts from your watched accounts in chronological order.',
 'Compare account observations, eligibility and simulated prices. Trade only in the extension.':'Compare fictional accounts, eligibility and simulated prices; buy and sell in the demo.',
 'Look up an exact professional username to begin. No fictional profiles or invented candles are included.':'Choose a fictional account from the directory to begin. Candles come from your simulated fills.',
 'Open an Instagram profile or search a known username.':'Choose a fictional profile from the directory.',
 'Find an account.':'Find a fictional account.',
 'Search your observed accounts, or enter an exact professional username or Instagram profile URL.':'Search the fictional directory by name or handle.',
 'Observe here; use the browser side panel to watch, enable a consented instrument or trade.':'Select a fictional account below to watch, buy, sell or allocate attention.',
 'Watch accounts in the extension':'Watch accounts in the Exchange',
 'Add an account to Watchlist in the extension.':'Add an account to Watchlist in the Exchange.',
 'Read the public posts returned for accounts you watch. This is a curated reader, not your Instagram home feed.':'Read fictional publications from watched accounts. This is not an Instagram feed.',
 'View original ↗':'Fictional publication',
 'Instagram publication preview':'Original synthetic visual study',
 'Instagram profile received.':'Demo profile loaded.', 'from Instagram…':'from the demo catalogue…', 'Instagram API unavailable:':'Demo profile unavailable:',
 'No action on Instagram.':'No external action.',
 'Observed '+ '':'Observed ',
 'API counts may be cached.':'All profile counts are synthetic scenario inputs.',
 'Recent API observation':'Recent synthetic observation', 'API observation, may be cached.':'Synthetic observation.', 'Fetching recent public posts from the authorised API.':'Loading fictional publications.', 'Identity is verified through the locally authorised API account.':'This demo handle is self-chosen; no external verification occurs.', 'bring their public posts into this reader.':'bring their fictional posts into this reader.', 'Instagram professional account':'Fictional account',
 'Load real 2026 posts.':'Load synthetic 2026 posts.',
 'Trade in the active extension.':'Start a demo session first.',
 'Instagram identity':'Demo identity',
 'This certificate records a local, consent-based simulated listing, not a real security.':'DEMO SPECIMEN - unverified handle and synthetic metrics; not a real security.',
 'SIMULATED MARKET / NO CASH VALUE':'FICTIONAL DEMO / NO CASH VALUE',
 'Public Research Preview':'Public Research Release',
 'Private simulation; no cash value.':'Fictional demo; no cash value.',
 'End session / switch account':'End demo / switch profile',
}
for a,b in replacements.items():html=html.replace(a,b)
# No operational links to real Instagram from synthetic content.
html=html.replace('<a href="${link(p)}" target="_blank" rel="noopener noreferrer">@${esc(p.handle)}</a>', '<span class="small">@${esc(p.handle)}</span>')
html=html.replace('<a href="${esc(z.url)}" target="_blank" rel="noopener noreferrer">Fictional publication</a>','<span class="small">Fictional publication</span>')
# Self-chosen handle is an unverified, session-local identity, separate from the catalogue.
html=html.replace('placeholder="@your_username"','placeholder="@your_handle"')
html=html.replace('</label><p class="small join-help">','</label><label for="demoAudience">Starting audience / fictional scenario<input id="demoAudience" type="number" min="0" max="1000000000" step="1" inputmode="numeric" placeholder="e.g. 2500" required><span class="small audience-help">Suggested: 250, 1,000, 2,500 or 10,000. At 1,000 followers, optional simulated listing becomes available.</span></label><p class="small join-help">',1)
html=html.replace('Verify account &amp; enter Social Exchange','Enter the demonstration').replace('Verify account & enter Social Exchange','Enter the demonstration')
html=html.replace('Enter your own exact Instagram username.','Enter a demo handle (letters, numbers, dots or underscores).')
html=html.replace("if(!validHandle(handle))return;joining=true;", "if(!validHandle(handle))return;try{prepareDemoMember(handle);}catch(e){$('membershipNote').textContent=e.message;return;}joining=true;")
# Original posts carry locally generated artwork; explicitly restrict safe image URLs to demo assets.
start=html.index('safe=x=>');end=html.index(',link=p=>',start)
html=html[:start]+"safe=x=>typeof x==='string'&&/^demo-assets\\/[a-z0-9-]+\\.svg$/.test(x)?x:''"+html[end:]
# Inject publication mode selector and screenshot gallery into Introduction.
entry=read_fragment('public/release-section.html')
html=html.replace('</div></section><section class="section" id="market"', '</div></section><section class="section" id="market"',1)
# find closing section of home precisely
pos=html.index('</section>',html.index('id="home"'));html=html[:pos]+entry+html[pos:]
# Distinguish the existing local research system from the new standalone public mode.
about_pos=html.index('>',html.index('id="about"'))+1
html=html[:about_pos]+'<p class="small" style="margin:0 0 24px">PUBLICATION NOTE / Figures describe the v0.8.6 connected local prototype; this v0.8.8 public demo uses the same market calculations with synthetic data and no external account access.</p>'+html[about_pos:]
# persistent demo context, reset on request. No imitation of real account.
html=html.replace('<body><header>', '<body><div class="demo-banner">PUBLIC DEMO / FICTIONAL DATA <button type="button" id="resetDemo">Reset demo</button></div><header>')
html=html.replace('</style></head>', read_fragment('public/demo-base.css') + '</style></head>',1)
# Add deterministic simulated observation updates and easy explicit reset.
boot=read_fragment('public/demo-runtime.js')
html=html.replace("'use strict';","'use strict';\n"+boot,1)
# ensure demo profile select value initially validated, remove links pretending ownership, no external API calls.
html=html.replace('render();lockMarket(true);startApp();', read_fragment('public/demo-controls.js'))
# no demo-only future claim, no production download confusion. Label documents and export names.
html=html.replace("'social-exchange-connected-ledger.json'","'social-exchange-demo-ledger.json'")
html=html.replace('Local testing','Synthetic public demonstration')
html=html.replace('DATA SOURCE / INSTAGRAM','DATA SOURCE / SYNTHETIC').replace('Graph API v27.0','Fictional scenario').replace('Authorised API queries, on demand. Market units and returns are fictional; no account is actually listed or affiliated.','No external account queries. All counts and market outcomes are simulated.')
html=html.replace('Initial allocation:','Initial simulated allocation:').replace('followers at entry.','fictional followers at entry.')
html=html.replace('Fictional demo; no cash value.','Public demo; no cash value.')
html=html.replace('Fictional profile / Social Exchange demonstration','Synthetic visual practice / Social Exchange demonstration')
# Link local files from repository-relative static site.
html=html.replace('href="/LICENSE"','href="LICENSE"')

# Explicit sample session with seven daily observations through the original market engine.
html=html.replace('acceptMembership();maybeIPO();});','acceptMembership();maybeIPO();if(examplePending)replayExample();});')
html=html.replace("function clearSessionUI(){sessionEpoch++", "function clearSessionUI(){examplePending=false;exampleActive=false;annualClock=null;demoOffset=0;demoStep=0;document.getElementById('exampleBadge').hidden=true;document.getElementById('exampleNote').hidden=true;document.getElementById('demoAudience').value='';document.getElementById('demoAudience').readOnly=false;sessionEpoch++")
html=html.replace('<button class="primary" data-page="market">Launch demo ↗</button>','<div class="demo-entry"><button class="primary" data-page="market">Start your own demo ↗</button><button type="button" id="exampleWeek">Load one-week example ↗</button></div>')
html=html.replace('<button id="acceptMembership" class="primary" disabled>','<p id="exampleNote" class="small" hidden>EXAMPLE / Seven simulated days, calculated from scripted orders. Review the terms before loading. <button type="button" id="exitExample">Start a custom session instead</button></p><button id="acceptMembership" class="primary" disabled>')
html=html.replace('<button type="button" id="resetDemo">Reset demo</button>','<span id="exampleBadge" hidden> / ONE-WEEK EXAMPLE</span><button type="button" id="resetDemo">Reset demo</button>')
html=html.replace('Fig. A / Four fictional visual practices; original computational specimens, not scraped publications or real profiles.','Fig. B / Four fictional visual practices; original computational specimens, not scraped publications or real profiles.')
a=html.index('<figure class="release-figure" style="max-width:100%">'); b=html.index('<div class="row"><a href="?presentation=terminal',a)
html=html[:a]+read_fragment('public/intro-figures.html')+html[b:]
html=html.replace('render();lockMarket(true);startApp();', read_fragment('public/example-replay.js'))
# Build the public styles after the original cascade, including native select arrow spacing.
html=html.replace('</style></head>', read_fragment('public/demo-layout.css') + '</style></head>')
html=html.replace("||!validHandle($('joinUsername').value.trim().replace(/^@/,''));","||!validHandle($('joinUsername').value.trim().replace(/^@/,''))||!$('demoAudience').value.trim()||!$('demoAudience').checkValidity();")
html=html.replace("$('joinUsername').addEventListener('change',updateJoin);","$('demoAudience').addEventListener('input',updateJoin);$('joinUsername').addEventListener('change',updateJoin);")
html=html.replace('<button data-page="market" class="primary">Launch public demo ↗</button>','<button data-page="market" class="primary">Start your own demo ↗</button><button type="button" id="exampleTop">Load one-week example ↗</button>')
html=html.replace("$('exitExample').onclick=", "$('exampleTop').onclick=()=>$('exampleWeek').click();$('exitExample').onclick=")
html=html.replace(' observed valuations ·',' simulated valuations ·').replace('Local simulated valuations only.','Simulated valuations calculated from demo activity.').replace('No historical reconstruction.','No real Instagram history.').replace('My profile is public and I consent to simulated listing when eligible.','I choose simulated listing for my fictional profile when eligible.')
html=html.replace("function save(){if(!activated", "function save(){if(replaying)return;if(!activated")
html=html.replace("function recordCapital(){const v=", "function recordCapital(){if(replaying)return;const v=")
# Guard render calls in the final public binding and direct status writes during bulk replay.
html=html.replace("function render(){ ", "function render(){ if(replaying)return; ")
html=html.replace("const series=(s.capitalHistory||[]).filter(v=>Number.isFinite(v.value)&&Number.isFinite(Date.parse(v.at))).slice(-120).sort", "const series=(s.capitalHistory||[]).filter(v=>Number.isFinite(v.value)&&Number.isFinite(Date.parse(v.at))).slice(exampleActive?-10000:-120).sort")
html=html.replace(".slice(-120),h=assets()", ".slice(exampleActive?-10000:-120),h=assets()")
html=html.replace("const span=Math.max(1,hi-lo),x=j=>111+j*430/Math.max(1,hist.length-1)", "const span=Math.max(1,hi-lo),x=j=>111+430*(Date.parse(hist[j].at)-Date.parse(hist[0].at))/Math.max(1,Date.parse(hist.at(-1).at)-Date.parse(hist[0].at))")
html=html.replace("hist.length+' recorded valuations / observation sequence / no backfill'", "hist.length+' simulated valuations / time-proportional axis'")
html=html.replace("html_placeholder_never_matches", "")
html=html.replace("Load one-week example", "Load 2026 example").replace("ONE-WEEK EXAMPLE", "2026 EXAMPLE").replace("Seven simulated days, calculated from scripted orders", "January 1–December 5, 2026 · synthetic daily observations and scripted orders").replace("example_week_", "example_2026_").replace("seven-day market trajectory", "2026 market trajectory").replace("One-week example. Actual rendered public demo after seven scripted days of observation and simulated trading.", "2026 example. Vector publication figure computed from the scripted January–December market session.").replace("One-week example portfolio", "2026 example portfolio").replace("docs/macbook-context.png", "docs/macbook-context.svg")
html=html.replace("0.8.8","0.8.12").replace("0.8.9","0.8.12")
html=html.replace('${h.pages} API pages · ', '${h.pages?`${h.pages} source batches`:"scripted catalogue"} · ')
html=html.replace('Load real 2026 posts.', 'Load synthetic 2026 posts.').replace(' API pages · ', ' source batches · ').replace('Counts observed at retrieval, not historic totals.', 'Synthetic interaction counts; not Instagram data.').replace('Bars count retrieved posts by publication month (UTC). Empty months mean no posts retrieved, not verified zero.', 'Bars count scripted publications by month (UTC). December is partial.').replace('Up to 250 posts per action, 3,000 retained per watched account; API may return fewer. Watched accounts retain data locally; others are session-only. No historical daily follower counts are inferred.', 'Fictional publication records are separate from follower observations and simulated trades.')
# The shared SVG chart implementations are injected before the boot call.
chart=(ROOT/'public_charts.js').read_text()
html=html.replace('render();lockMarket(true);startApp();',chart+'\nrender();lockMarket(true);startApp();',1)

# Demo presentation uses compact UI, but research links remain public and no fake browser integration.
(SITE/'index.html').write_text(html)
for name in ['README.md','ROADMAP.md','RIGHTS.md','LICENSE','VALIDATION.md','PUBLISH.md']:
 shutil.copy2(ROOT/name,SITE/name)
(SITE/'README.md').write_text((ROOT/'README.md').read_text().replace('[Preview locally](site/index.html)', '[Preview locally](index.html)'))
shutil.copytree(ROOT/'docs',SITE/'docs',dirs_exist_ok=True)
(SITE/'demo-assets').mkdir(exist_ok=True)
from specimen_assets import generate_specimens
generate_specimens(SITE/'demo-assets')
(SITE/'.nojekyll').touch()
print('Built public site:',SITE)
