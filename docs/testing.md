# Testing

The [test report](test-report/README.md) shows every feature, every test case with its steps, the checked results and pictures. It also says what is not covered.

## The suites

| Suite | Covers |
|---|---|
| `tests/` | Logic, imports, keys, risk rules, sign-in, storage |
| `complete_sweep` | Every menu entry, shortcut, setting, session page, text tool, button and connection type |
| `brain_tools_sweep` | Every tool of the AI assistant, with its real effect |
| `dvsynq_sweep` | Every panel and the `dvsynq` command |
| `ui_sweep` | Sessions, tabs, search, text tools, themes, settings |
| `chat_sweep` | Queue, Send now, approval cards, colours, opening sessions, versions, reload |
| `capture_sweep` | Screenshots, hiding and blacking out, export of chats and terminal output |
| `ai_helpers_sweep` | All 16 provider protocols, approval modes, attachments |
| `features_130_sweep` | Formatting, Page view, MultiExec, Safe diagnosis |
| `tunnel_import_sweep`, `tunnel_matrix_sweep` | Imports and every kind of tunnel, with real traffic |
| `rag_sweep`, `npp_ocr_sweep` | Document search, encodings, text recognition |
| `putty_settings_sweep` | Every PuTTY setting, against real servers, proxies and a serial line |
| `tools_sweep` | Text and network tools compared with the system's own tools, and global settings |
| `tests/mac/native_e2e.py` | The real app window, with real key presses, the Keychain, Finder and the pasteboard |
| `tests/mac/app_e2e.sh` | The installed app from the DMG |
| `run_e2e` | Questions to a live AI model. Needs an API key |

`complete_sweep` and `brain_tools_sweep` read the list of menu entries and tools from the running app, and fail when one of them has no test.

## Run the tests

Unit tests run on macOS and Linux:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q tests
```

The scenario suites create accounts and start SSH servers. Run them only on a Mac you can erase. GitHub Actions does this on Apple silicon and on Intel:

```bash
sudo CI=1 bash tests/mac/setup_host.sh                 # test accounts and SSH servers
bash tests/mac/run_suites.sh /tmp/results               # everything
bash tests/mac/run_suites.sh /tmp/results chat_sweep    # one suite
```

A new scenario needs a line in `tests/test_cases.txt`. GitHub Actions runs all suites for every push on both kinds of Mac, on Intel with a real Kubernetes cluster. A release is published only when all of them pass.
