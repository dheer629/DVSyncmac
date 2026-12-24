# Test report: DVSynq 1.1.41

| | Apple silicon | Intel |
|---|---|---|
| macOS | 15.8.3 | 15.8.3 |
| Test cases passed | **357 of 357** | **357 of 357** |
| Single results checked | 1803 | 1802 |
| Installed app from the DMG | 15 of 15 checks | 15 of 15 checks |
| Unit tests | 442 passed, 22 skipped | 442 passed, 22 skipped |
| Kubernetes behind `kubectl` | sample data | a real cluster in the Kubernetes panel tests |

Run on 2026-12-24 on GitHub's Macs, for commit `9de9ea4`.

- [Feature list](features.md): every menu entry, setting, shortcut, AI tool and command
- [test-cases.csv](test-cases.csv): all test cases with steps and results, for Excel or a test management tool

## Results

| Area | Test cases | Results checked | Passed on Apple silicon | Passed on Intel |
|---|---|---|---|---|
| [Start, look and window](start-look-and-window.md) | 49 | 335 | 49 of 49 | 49 of 49 |
| [Sessions and settings](sessions-and-settings.md) | 30 | 138 | 30 of 30 | 30 of 30 |
| [Connections](connections.md) | 17 | 58 | 17 of 17 | 17 of 17 |
| [Terminal](terminal.md) | 31 | 169 | 31 of 31 | 31 of 31 |
| [Several terminals at once](several-terminals-at-once.md) | 10 | 52 | 10 of 10 | 10 of 10 |
| [Automation](automation.md) | 8 | 30 | 8 of 8 | 8 of 8 |
| [Files](files.md) | 13 | 50 | 13 of 13 | 13 of 13 |
| [Tunnels and proxies](tunnels-and-proxies.md) | 27 | 97 | 27 of 27 | 27 of 27 |
| [Kubernetes and monitoring](kubernetes-and-monitoring.md) | 5 | 25 | 5 of 5 | 5 of 5 |
| [Tools and documents](tools-and-documents.md) | 12 | 64 | 12 of 12 | 12 of 12 |
| [Knowledge base and history](knowledge-base-and-history.md) | 28 | 123 | 28 of 28 | 28 of 28 |
| [AI assistant: chat](ai-assistant-chat.md) | 23 | 86 | 23 of 23 | 23 of 23 |
| [AI assistant: safety](ai-assistant-safety.md) | 10 | 64 | 10 of 10 | 10 of 10 |
| [AI assistant: every tool](ai-assistant-every-tool.md) | 19 | 131 | 19 of 19 | 19 of 19 |
| [AI providers](ai-providers.md) | 6 | 51 | 6 of 6 | 6 of 6 |
| [Command line](command-line.md) | 8 | 48 | 8 of 8 | 8 of 8 |
| [The real Mac window](the-real-mac-window.md) | 22 | 80 | 22 of 22 | 22 of 22 |
| [Every PuTTY setting](every-putty-setting.md) | 29 | 103 | 29 of 29 | 29 of 29 |
| [Options compared with the system's own tools](options-compared-with-the-system-s-own-tools.md) | 10 | 99 | 10 of 10 | 10 of 10 |

## How complete the tests are

Measured while the tests ran, not estimated:

| Part | Reached by the end-to-end tests |
|---|---|
| Tools of the AI assistant | 76 of 76 (100%) |
| API addresses | 83 of 99 (83%) |
| Functions of the interface (measured with the same tests in Chrome) | 1619 of 1840 (87%) |

The rest is mostly error handling, rare cases and shortcuts to functions that a test reached another way. The addresses in the table are those reached by the window suites. The others are covered too: `test_api.py` checks that every address refuses a request without the session token, and calls the remaining ones; the test of the real window saves files and uses the macOS panels; unit tests run the browser sign-ins against a local server.

## How the Mac was tested

- **The real window.** `native_e2e.py` drives DVSynq's own window with real key presses, and checks results outside it: files on the host, the pasteboard, the Keychain, HTTP answers through a tunnel.
- **The installed app.** The DMG is opened, the app copied to Applications, started from Finder, used, quit and started again.
- **All other suites** run in WebKit, the engine of the app's window, with Mac keys.

Tests without a window, such as most tunnel tests, have no picture. Pictures are from the Apple silicon Mac.

## What was real

| Part | Used in the test |
|---|---|
| SSH, SFTP, SCP, tunnels | macOS's own OpenSSH: forwarding on, forwarding off, no SFTP, keys only. Real traffic and checksums |
| X11, SSH agent | A real X server and program (XQuartz), a real SSH agent |
| Telnet, raw TCP, serial | Small servers written for the test, because macOS has none, and a pair of virtual serial lines |
| Kubernetes on Intel | A real cluster for the panel and command-line tests |
| Files and documents | Real PDF, Word, Excel, PowerPoint, pictures, scans and text files in many encodings |
| Imports | PuTTY, SuperPuTTY, MobaXterm, SecureCRT and OpenSSH files, and `.ppk` and `.pem` keys |

All names, hosts and people in the pictures are invented.

## What was not real, and what is not covered

- **AI answers.** A scripted model answered, so that every tool, card and rule could be tested the same way each time. The quality of a real model's answers was not tested.
- **AI provider accounts.** All 16 providers were tested against a local server that checks the request. No request went to the providers themselves.
- **Kubernetes on Apple silicon.** GitHub's Apple silicon Macs cannot start a virtual machine, so sample data answered `kubectl`.
- **RDP, VNC and SFTP apps.** The test checks that DVSynq asks macOS to open the right address. The programs themselves were not started.
- **A physical serial port, and macOS 14.** The tests ran on macOS 15.

## Run it yourself

Use only a Mac you can erase: the tests create accounts and start SSH servers. [Testing](../testing.md) has the commands.
