# Troubleshooting

## SSH: authentication failed
- Check username and authentication method in the session. "auto" tries agent, keys in `~/.ssh`, then password.
- RHEL hosts with PAM often use keyboard-interactive; DVSynq falls back to it automatically when a password is known.
- PuTTY `.ppk`, OpenSSH and `.pem` keys work as they are, no conversion needed. If the key is refused, check the user name (cloud images use `ec2-user`, `ubuntu`, `admin` ...).
- "Private key file not found" after importing sessions from another computer: import the key file on this one (Session settings → SSH → Auth → **Import key…**).
- Encrypted key: you are asked for the passphrase.
- Account locked / expired password: log in once with PuTTY to change it.

## SSH: HOST KEY MISMATCH
The server key differs from the one stored in `~/Library/Application Support/DVSynq/known_hosts`. Possible man-in-the-middle, or the server was rebuilt. Verify the fingerprint with the server owner, then remove the line for that host from known_hosts.

## SSH: connection timed out / refused
- Timeout: firewall, VPN not connected, wrong IP. Tools → Network → TCP check host:22.
- Refused: sshd not running or a different port.
- Through a bastion: set "jump host" in the session to the saved bastion session.

## Connection drops after idle time
Set keepalive (session or Settings → keepalive seconds, default 30). Enable auto-reconnect for flaky links.

## kubectl with OIDC asks to log in
Commands using kubelogin/oidc-login print a device-code URL. DVSynq shows a toast with the link and code. Open it, sign in, then re-run the command.

## Garbled characters / line drawing
Set the session encoding (utf-8 default; some old devices need latin-1) and terminal type (xterm-256color, vt100).

## Serial port busy
Another program (PuTTY, device manager tool) holds the COM port. Close it. Check the baud rate / parity / stop bits.

## X11 forwarding shows nothing
Install XQuartz (`brew install --cask xquartz`), log out and in, start it, set display `localhost:0`, enable X11 on the session, and make sure the server has `X11Forwarding yes` and `xauth` installed.

## macOS says DVSynq cannot be opened (unidentified developer)
The app is not notarised by Apple. Open it once, then go to System Settings → Privacy & Security and click **Open Anyway**. This is asked once per version.

## macOS asks to use the Keychain
DVSynq keeps the key for saved passwords in the login Keychain. Choose **Always Allow**. The question can come back after an update. If you deny it, saved passwords cannot be read and DVSynq asks for them at login.

## No route to host for machines on the local network
Allow DVSynq in System Settings → Privacy & Security → Local Network, then reconnect.

## kubectl or helm not found in a local tab
DVSynq uses the PATH of your login shell plus Homebrew. Set PATH in `~/.zprofile`, then restart DVSynq.

## AI agent: HTTP 401 / 403
Check the selected provider, endpoint, account and model. In Settings → AI agent, sign in or enter the provider key, test the connection and save. Save the proxy and CA file before browser sign-in. Some services require a deployment name or separate API permission.

## AI agent: empty answers
The model spent the output budget on reasoning. Set max tokens to 0 (auto) or pick another model. Reasoning is shown under "Thought process".

## AI agent behind a corporate proxy
Settings → AI → Advanced: proxy URL (`http://proxy:8080`) and CA bundle file (corporate root CA in PEM). HTTPS_PROXY environment variable also works.

## AI agent refuses to run a command
AI shell commands require approval in every mode. Read-only also refuses changes. Ask prompts for changes. Auto can approve eligible non-terminal actions. Inspect the target and command before approving.

## SFTP: permission denied
The SSH user cannot read/write that path. Use sudo in the terminal, or copy via /tmp.

## Session logs are empty
Logging starts when you enable it (tab menu or session setting). Check Settings → log folder.
