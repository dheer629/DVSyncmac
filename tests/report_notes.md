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
