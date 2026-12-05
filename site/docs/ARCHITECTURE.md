# Source architecture / v0.8.12

The local browser preview and the synthetic public demonstration share a source
assembly pipeline. `index.html` and `site/` are checked-in generated outputs for
direct opening and deployment. Edit the source fragments, not the generated HTML.

## Layout

- `src/index.template.html` — local interface markup and assembly placeholders.
- `src/css/local.css` — local presentation and responsive styles.
- `src/js/` — ordered classic-script fragments for state/API, market mechanics,
  reports, search and directory, attention, activity history, membership,
  portfolio/risk, document exports and event bindings.
- `src/public/` — public-only synthetic runtime, replay, UI controls, figures
  and styles. The existing `public_charts.js` supplies public chart overrides.
- `build_local.py` — deterministic source assembly, no third-party dependencies.
- `build_public.py` — public-mode transformations and static site generation.
- `server.py` and `extension/` — local-only authorised adapter and browser panel.

The JavaScript fragments are assembled in the explicit order in `build_local.py`
into one classic-script scope. They are not independent ES modules and still
share state. Public mode retains the existing string transformations. Future
changes to shared code must preserve their contracts or update the transformations
and corresponding tests. This avoids changing runtime execution, the local wallet
format, the standalone demo, or the extension's origin and security boundaries.

## Development

From the repository root:

```sh
python3 build_local.py
python3 build_public.py
python3 build_local.py --check
python3 -m unittest test_local test_history
```

Commit the edited source fragments and regenerated outputs together. CI checks
that the local bundle is current and that rebuilding does not alter the checked-in
public HTML. The local adapter assembles from the source when starting; it does not
expose the source tree as additional HTTP routes. The published site continues to
use only the static `site/` directory. Browser checks (`test_terminal.py`,
`test_public.py`, `test_figures.py`) require Playwright and Chromium.
