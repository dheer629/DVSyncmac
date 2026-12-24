# Connections

[Test report](README.md) · 17 test cases

## TC-080 Connect (double-click) + logon actions + startup commands

Apple silicon: **✅ Passed** · 1.4 s. Intel: **✅ Passed** · 2.3 s.

**Steps**

1. Double-click a session with logon actions and startup commands

**Checked results**

- ✅ connected to real OpenSSH
- ✅ logon action (expect/send) ran
- ✅ startup command ran
- ✅ remote shell works (whoami = opsuser)

![TC-080: Connect (double-click) + logon actions + startup commands](images/tc-080.webp)

## TC-081 Quick connect user@host:port with password prompt

Apple silicon: **✅ Passed** · 2.0 s. Intel: **✅ Passed** · 2.2 s.

**Steps**

1. Type user@host:port in the quick connect box
2. Type the password in the terminal

**Checked results**

- ✅ password asked in the terminal (opsuser@127.0.0.1's password:)
- ✅ quick connect + password typed in the terminal -> connected
- ✅ the password is never shown

![TC-081: Quick connect user@host:port with password prompt](images/tc-081.webp)

## TC-082 Quick connect understands host, port and ssh command forms

Apple silicon: **✅ Passed** · 2.7 s. Intel: **✅ Passed** · 2.5 s.

**Steps**

1. Type user@host:port, "ssh user@host -p 2223" and "ssh -p 2224 user@host"

**Checked results**

- ✅ quick connect 'opsuser@127.0.0.1:2222'
- ✅ quick connect 'ssh opsuser@127.0.0.1 -p 2223'
- ✅ quick connect 'ssh -p 2224 opsuser@127.0.0.1'

![TC-082: Quick connect understands host, port and ssh command forms](images/tc-082.webp)

## TC-083 Telnet to a real telnet server

Apple silicon: **✅ Passed** · 1.7 s. Intel: **✅ Passed** · 1.8 s.

**Steps**

1. Connect to a telnet server
2. Run commands
3. Ask for the terminal type and the window size

**Checked results**

- ✅ connected to a real telnet server
- ✅ commands run and output returns
- ✅ terminal type is negotiated
- ✅ window size is negotiated

![TC-083: Telnet to a real telnet server](images/tc-083.webp)

## TC-084 Raw TCP connection with local echo

Apple silicon: **✅ Passed** · 1.5 s. Intel: **✅ Passed** · 1.5 s.

**Steps**

1. Connect to a raw TCP service with local echo
2. Type a line

**Checked results**

- ✅ banner of the raw service is shown
- ✅ typed bytes arrive unchanged
- ✅ local echo 'Force on' shows what is typed; the server sends no echo

![TC-084: Raw TCP connection with local echo](images/tc-084.webp)

## TC-085 Serial line (real pseudo-terminal pair)

Apple silicon: **✅ Passed** · 0.8 s. Intel: **✅ Passed** · 0.8 s.

**Steps**

1. Open a serial line at 9600 8N1
2. Exchange text with the device

**Checked results**

- ✅ serial line opened at 9600 8N1
- ✅ the device's output is shown
- ✅ typed text reaches the device

![TC-085: Serial line (real pseudo-terminal pair)](images/tc-085.webp)

## TC-086 Local shell

Apple silicon: **✅ Passed** · 1.1 s. Intel: **✅ Passed** · 1.1 s.

**Steps**

1. Open a local shell
2. Run a command

**Checked results**

- ✅ local shell runs on this PC
- ✅ quick connect 'local' is answered (opens a shell or explains)

![TC-086: Local shell](images/tc-086.webp)

## TC-087 RDP, VNC, PuTTY, WinSCP and folders open in their own programs (recorded start commands)

Apple silicon: **✅ Passed** · 0.7 s. Intel: **✅ Passed** · 0.8 s.

**Steps**

1. Open an RDP and a VNC session
2. Choose Open in PuTTY and Open in WinSCP
3. Open the data folder

**Checked results**

- ✅ started: rdp://full%20address=s:192.0.2.10:3390
- ✅ started: vnc://192.0.2.11:5901
- ✅ started: ssh://opsuser@127.0.0.1:2222
- ✅ started: sftp://opsuser@127.0.0.1:2222/
- ✅ started: &lt;data folder>

![TC-087: RDP, VNC, PuTTY, WinSCP and folders open in their own programs (recorded start commands)](images/tc-087.webp)

## TC-088 SSH agent sign-in and agent forwarding

Apple silicon: **✅ Passed** · 1.5 s. Intel: **✅ Passed** · 1.0 s.

**Steps**

1. Load a key in the SSH agent
2. Connect with method Agent
3. List the forwarded key on the server

**Checked results**

- ✅ signed in with the key in the SSH agent, no password
- ✅ agent forwarding: the server can use the key

![TC-088: SSH agent sign-in and agent forwarding](images/tc-088.webp)

## TC-089 X11 forwarding with a real X server

Apple silicon: **✅ Passed** · 11.9 s. Intel: **✅ Passed** · 11.7 s.

**Steps**

1. Start an X server
2. Connect with X11 forwarding
3. Run an X program on the server

**Checked results**

- ✅ the server gets a DISPLAY
- ✅ a real X program on the server reaches the X server here

![TC-089: X11 forwarding with a real X server](images/tc-089.webp)

## TC-090 PuTTY .ppk keys and an EC2 .pem on a key-only server (EC2 style)

Apple silicon: **✅ Passed** · 9.5 s. Intel: **✅ Passed** · 10.4 s.

**Steps**

1. Import PuTTY .ppk keys and an EC2 .pem
2. Connect to a server that accepts keys only

**Checked results**

- ✅ PuTTY sessions with .ppk keys imported
- ✅ PublicKeyFile -> key file, user ec2-user, port 2225
- ✅ Ed25519 .ppk (v3): connected to the key-only server without any password
- ✅ logged in as ec2-user
- ✅ RSA .ppk (v2, older PuTTYgen): connected
- ✅ passphrase-protected .ppk: terminal asks 'Passphrase for the private key'
- ✅ correct passphrase: connected
- ✅ Import key… copies the .pem into DVSynq and fills the path; method switches to key
- ✅ session with the imported .pem: connected as ec2-user
- ✅ key-only server and no key: clear advice instead of a pointless password prompt

![TC-090: PuTTY .ppk keys and an EC2 .pem on a key-only server (EC2 style)](images/tc-090.webp)

## TC-091 Automatic reconnect after the server drops the connection

Apple silicon: **✅ Passed** · 4.0 s. Intel: **✅ Passed** · 4.2 s.

**Steps**

1. Switch on automatic reconnect
2. Kill the connection on the server

**Checked results**

- ✅ the drop is noticed
- ✅ DVSynq connects again by itself
- ✅ the new connection works

![TC-091: Automatic reconnect after the server drops the connection](images/tc-091.webp)

## TC-092 Duplicate tab + reconnect

Apple silicon: **✅ Passed** · 5.3 s. Intel: **✅ Passed** · 5.4 s.

**Steps**

1. Duplicate a tab
2. Reconnect it

**Checked results**

- ✅ duplicate tab opened + connected
- ✅ reconnect works

![TC-092: Duplicate tab + reconnect](images/tc-092.webp)

## TC-093 Commands stay pinned to the connection they were sent to

Apple silicon: **✅ Passed** · 2.3 s. Intel: **✅ Passed** · 2.1 s.

**Steps**

1. Prepare a command for a tab
2. Reconnect that tab
3. Send the command

**Checked results**

- ✅ reconnect gives the tab a new connection id
- ✅ a command addressed to the old connection is rejected

![TC-093: Commands stay pinned to the connection they were sent to](images/tc-093.webp)

## TC-094 PuTTY key: import a .ppk in the session editor

Apple silicon: **✅ Passed** · 1.1 s. Intel: **✅ Passed** · 1.2 s.

**Steps**

1. Open the Auth page of a session
2. Choose Import key and select a .ppk
3. Read its type and fingerprint

**Checked results**

- ✅ Import key… reads a PuTTYgen v3 key: type, protection and fingerprint shown
- ✅ the key is copied into the data folder, readable only by this user
- ✅ session saved with the key

![TC-094: PuTTY key: import a .ppk in the session editor](images/tc-094.webp)

## TC-095 PuTTY key: connect with the passphrase on real OpenSSH

Apple silicon: **✅ Passed** · 2.1 s. Intel: **✅ Passed** · 3.1 s.

**Steps**

1. Connect with a protected .ppk
2. Type a wrong passphrase, then the right one

**Checked results**

- ✅ asks for the passphrase in the terminal, says when it is wrong
- ✅ the passphrase is never shown
- ✅ logged in with the .ppk key, no password

![TC-095: PuTTY key: connect with the passphrase on real OpenSSH](images/tc-095.webp)

## TC-096 PuTTY key: sessions from a .reg export connect with their .ppk

Apple silicon: **✅ Passed** · 5.0 s. Intel: **✅ Passed** · 5.5 s.

**Steps**

1. Import three PuTTY sessions with key files
2. Open each
3. Open one whose key file is missing

**Checked results**

- ✅ 3 PuTTY sessions with key files imported
- ✅ BRAVO rsa v2 ppk: opens at once with its key, nothing asked
- ✅ CHARLIE ecdsa v3 ppk: opens at once with its key, nothing asked
- ✅ key file missing on this computer: named in the terminal, password still works

![TC-096: PuTTY key: sessions from a .reg export connect with their .ppk](images/tc-096.webp)
