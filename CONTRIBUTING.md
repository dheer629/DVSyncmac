# Contributing

## Set up

You need a Mac with Python 3.12:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m dvsynq --browser
```

`--browser` opens the app in a browser, which is the quickest way to work on the interface.

## Project layout

| Path | Contents |
|---|---|
| `dvsynq/` | The application |
| `dvsynq/server.py` | Local web server and API |
| `dvsynq/terminal_mgr.py` | Terminals and SSH connections |
| `dvsynq/ai/` | Brain: agent, risk rules, command explanations, providers, sign-in |
| `dvsynq/static/` | The interface, in plain JavaScript and CSS |
| `dvsynq/kb/` | Built-in help that Memory and Brain can search |
| `docs/` | This documentation and its images |
| `tests/`, `tests/e2e/` | Unit tests and browser scenarios |
| `tools/` | Build, screenshots, guide, test report and qualification |
| `dvsynq/mac.py`, `dvsynq/static/platform.js` | Everything that is specific to the Mac |
| `tests/mac/` | The real window, the installed app, and the test servers on a Mac |

## Before you submit

```bash
python -m pyflakes dvsynq tests
python -m pytest -q tests
```

- Add a test for every fix and feature. See [Testing](docs/testing.md).
- Never commit keys, real host names, addresses, user names or customer data. Use `example.net` and the addresses `192.0.2.0/24`.
- A command that Brain can run must pass through the approval card.

## Update the documentation

Write for a reader who has the app open: short sentences, the task first, the exact names on the screen. Update `docs/` and the built-in help in `dvsynq/kb/` together.

The guides follow those of the [Windows edition](https://github.com/dheer629/DVSynq). `tools/convert_docs.py` brings them over and stops when a sentence needs a Mac version. Pictures are taken from the running app on a Mac you can erase (GitHub Actions does it on every push):

```bash
sudo CI=1 bash tests/mac/setup_host.sh
sudo python tools/make_screenshots.py --prepare
python tools/make_screenshots.py              # all pictures
python tools/make_screenshots.py brain-card   # only some
```

Build the PDF guide from the pages in `docs/`. The command also reports broken links and missing or unused pictures:

```bash
python tools/make_guide.py 1.1.41
```

## Build and release

`bash tools/build_mac.sh` builds the app and the DMG for your Mac's chip in `dist/`. To release:

1. Change the version in `dvsynq/__init__.py` and `tests/test_dvsynq.py`.
2. Update `CHANGELOG.md`, write `docs/RELEASE_NOTES.md` and build the guide.
3. Push to `main`. When every suite passes on both kinds of Mac, GitHub Actions publishes the release with both DMGs, the guide and checksums.

Every push to `main` with a new version publishes a release, so use a branch for unfinished work.
