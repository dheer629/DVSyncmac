# Getting started

## Install

You need macOS 14 or later. Download the file for your Mac from the [latest release](https://github.com/dheer629/DVSyncmac/releases/latest), together with `SHA256SUMS.txt`. **Apple menu → About This Mac** shows which chip you have.

| Your Mac | File |
|---|---|
| Apple silicon (M1 and later) | `DVSynq-1.1.41-AppleSilicon.dmg` |
| Intel | `DVSynq-1.1.41-Intel.dmg` |

1. Compare the hash of your download with its line in `SHA256SUMS.txt`:

   ```bash
   shasum -a 256 ~/Downloads/DVSynq-1.1.41-AppleSilicon.dmg
   ```

2. Open the DMG and drag **DVSynq** to **Applications**.
3. Open DVSynq. macOS blocks it, because the build is not notarised by Apple. Go to **System Settings → Privacy & Security**, choose **Open Anyway** and confirm. This is asked once per version.

macOS can ask three more questions:

| Question | Why | Answer |
|---|---|---|
| Find devices on local networks | SSH to machines on your own network | Allow |
| Use the Keychain item "DVSynq AI" | Reads the key that protects saved passwords, usually after an update | Always Allow |
| Access Desktop, Documents or Downloads | Transfer reads or saves files there | Allow, if you use those folders |

**Check the installation:** run `/Applications/DVSynq.app/Contents/MacOS/DVSynq --smoke` in Terminal. Exit code 0 means that all checks passed.

### Upgrade

Quit DVSynq, open the new DMG and replace the app in Applications. Sessions, credentials and settings are kept.

### Move from Windows

On the Windows computer choose **File → Export configuration**, include passwords if you want them, and set a passphrase. On the Mac choose **File → Import sessions** and select that file.

## Open your first terminal

![The start screen, with Import, Export and New session](images/start-screen.webp)

1. Press **⌘T**, type `local://` and press Enter. A shell opens on your own Mac.
2. Press **⌘T** again, type `user@host` and press Enter to connect with SSH. DVSynq asks for the password in the terminal. Nothing is shown while you type.
3. Press **⌘N** to save a session you will use again.

To bring your existing sessions, choose **Import sessions** on the start screen. See [Import](sessions.md#import-from-another-program).

> **Host keys:** DVSynq remembers the key of a server the first time you connect. If it later says that the key changed, stop and check with the owner of the server.

## The window

![The session tree on the left, three open tabs, and the command bar at the bottom](images/workspace.webp)

| Area | What it is for |
|---|---|
| Menu bar | Every feature. The menu bar at the top of the screen has the most used ones. |
| Quick connect | Type an address and press Enter |
| Left panels | **Connect** (sessions), **Tunnels**, **Flow** (snippets and scripts) and **Tools** |
| Tabs | One per terminal, each with its own colour |
| Command bar | Send a command to the current tab, checked tabs or all tabs |
| Right panels | **Brain**, **Transfer**, **Kube**, **Pulse**, **Memory** and **Documents**. Open them from **View**. |

DVSynq starts with only the essentials. **⌥⌘T** shows the toolbar, and **⇧⌘P** finds any action, session or theme by name.

![The toolbar opened above the terminal](images/toolbar.webp)

## Next steps

- [Set up your sessions](sessions.md)
- [Work with several hosts](terminal.md#send-one-command-to-several-hosts)
- [Connect an AI provider](ai-providers.md)
