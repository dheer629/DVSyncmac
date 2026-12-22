DVSynq AI for the Mac: SSH tabs, SFTP/SCP, tunnels, Kubernetes, monitoring and an approval-gated AI assistant in one native window.

| Your Mac | Download |
|---|---|
| Apple silicon (M1 and later) | `DVSynq-1.1.36-AppleSilicon.dmg` |
| Intel | `DVSynq-1.1.36-Intel.dmg` |

macOS 14 or later. Compare the file with `SHA256SUMS.txt`: `shasum -a 256 DVSynq-1.1.36-AppleSilicon.dmg`

**First start.** This build is not notarised by Apple, so macOS blocks it the first time. Drag DVSynq to Applications, open it once, then choose **System Settings → Privacy & Security → Open Anyway**.

**New in this version**

- New MOPs and user cheat sheets are also saved in the local RAG folder (`~/Library/Application Support/DVSynq/kb`), so Memory and Brain find them at once.
- Tools → **New cheat sheet**: Markdown, TXT, HTML and PDF.
- **PuTTY `.ppk` keys work**, version 2 and 3, with or without a passphrase. **Import key…** in Session settings → SSH → Auth copies one into DVSynq.
- **Company sign-in** for custom AI APIs: browser SSO, or a token from a command.
- **Custom AI APIs** and **Find local AI**: company gateways, Ollama, LM Studio, llama.cpp, vLLM and other servers on this Mac or your network.
- **Fixed: Transfer could freeze** at "starting…" when the file list refreshed at the same time.
- Fixed: SCP file lists from Mac and BSD hosts without SFTP. Esc closes a dialog after you click in it. **Continue with ChatGPT** sends the request format OpenAI requires.
- Certificate days left are computed on the host.

Same features, sessions and export format as DVSynq 1.1.36 for Windows. Move your setup with **File → Export configuration** on the PC and **File → Import** on the Mac.

[User guide](https://github.com/dheer629/DVSyncmac/blob/main/docs/USER_GUIDE.md) · [Feature gallery](https://github.com/dheer629/DVSyncmac/blob/main/docs/GALLERY.md) · [Test report](https://github.com/dheer629/DVSyncmac/blob/main/docs/validation/1.1.36/README.md)
