"""Assemble the self-contained local HTML from ordered source fragments.

The shared classic-script scope and source order are intentional: this is a
source decomposition, not a conversion to independent ES modules.
"""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'src'
LOCAL_JS = (
    'state-and-api.js',
    'market-engine.js',
    'reports-and-navigation.js',
    'directory-and-session-events.js',
    'attention-and-profile-detection.js',
    'history-and-terminal.js',
    'membership-and-wallet.js',
    'portfolio-and-risk.js',
    'document-export.js',
    'ui-bindings-and-startup.js',
)


def read_fragment(relative):
    return (SOURCE / relative).read_bytes().decode('utf-8')


def compose_local():
    html = read_fragment('index.template.html')
    fragments = {
        '@@LOCAL_CSS@@': read_fragment('css/local.css'),
        '@@ERROR_JS@@': read_fragment('js/error-handler.js'),
        '@@LOCAL_JS@@': ''.join(read_fragment('js/' + name) for name in LOCAL_JS),
    }
    for marker, content in fragments.items():
        if html.count(marker) != 1:
            raise ValueError('Expected exactly one template marker: ' + marker)
        html = html.replace(marker, content, 1)
    return html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='Fail if index.html is stale')
    args = parser.parse_args()
    output = ROOT / 'index.html'
    compiled = compose_local().encode('utf-8')
    if args.check:
        if not output.exists() or output.read_bytes() != compiled:
            parser.exit(1, 'index.html is stale; run python3 build_local.py\n')
        print('Local bundle matches source.')
    else:
        output.write_bytes(compiled)
        print('Built local bundle:', output)


if __name__ == '__main__':
    main()
