# The real Mac window

[Test report](README.md) · 22 test cases

## TC-297 Start: native window and menu bar

Apple silicon: **✅ Passed** · 0.9 s. Intel: **✅ Passed** · 2.7 s.

**Steps**

1. Start DVSynq from Python with its own window
2. Look at the window, the status bar and the menu bar at the top of the screen

**Checked results**

- ✅ running on macOS
- ✅ page runs in the native WKWebView window
- ✅ status bar shows the version
- ✅ system font and Menlo terminal font
- ✅ open-file limit raised for many sessions
- ✅ macOS menu bar in the usual order

![TC-297: Start: native window and menu bar](images/tc-297.webp)

## TC-298 Import SuperPuTTY sessions

Apple silicon: **✅ Passed** · 1.5 s. Intel: **✅ Passed** · 2.3 s.

**Steps**

1. Choose File > Import sessions
2. Select a Sessions.XML with seven sessions

**Checked results**

- ✅ 7 sessions imported from SuperPuTTY XML
- ✅ folders kept

![TC-298: Import SuperPuTTY sessions](images/tc-298.webp)

## TC-299 SSH login typed on the keyboard

Apple silicon: **✅ Passed** · 4.8 s. Intel: **✅ Passed** · 6.2 s.

**Steps**

1. Open a session without a password
2. Type the password on the keyboard
3. Run sw_vers and whoami

**Checked results**

- ✅ password asked inside the terminal, like PuTTY
- ✅ logged in to real OpenSSH with a typed password
- ✅ typed command ran on the host as opsuser

![TC-299: SSH login typed on the keyboard](images/tc-299.webp)

## TC-300 Copy, paste and Control keys

Apple silicon: **✅ Passed** · 10.9 s. Intel: **✅ Passed** · 12.4 s.

**Steps**

1. Type Unicode text
2. Press Command+C and Command+V
3. Press Control+C and Control+A

**Checked results**

- ✅ Unicode typed and shown
- ✅ Command+C puts the selection on the Mac pasteboard
- ✅ Command+V pastes once, UTF-8 intact
- ✅ Control+C goes to the shell and interrupts it
- ✅ Control+A moves to the start of the line (not Select All)

![TC-300: Copy, paste and Control keys](images/tc-300.webp)

## TC-301 Find in a real macOS log

Apple silicon: **✅ Passed** · 6.6 s. Intel: **✅ Passed** · 6.7 s.

**Steps**

1. Show 60 lines of the macOS install log
2. Press Command+F and search

**Checked results**

- ✅ Command+F opens Find
- ✅ a match is selected in the terminal

![TC-301: Find in a real macOS log](images/tc-301.webp)

## TC-302 Mac keyboard shortcuts

Apple silicon: **✅ Passed** · 4.9 s. Intel: **✅ Passed** · 5.9 s.

**Steps**

1. Press Command+T, Command+N, Shift+Command+P and the other shortcuts on the keyboard

**Checked results**

- ✅ Option+Command+F opens Find and Replace
- ✅ Command + and Command 0 zoom and restore
- ✅ Command+K clears scrollback
- ✅ Command+/ opens the shortcut guide with Mac keys

![TC-302: Mac keyboard shortcuts](images/tc-302.webp)

## TC-303 Local shell on this Mac

Apple silicon: **✅ Passed** · 9.7 s. Intel: **✅ Passed** · 30.6 s.

**Steps**

1. Open a local terminal
2. Look for Homebrew on the PATH

**Checked results**

- ✅ local tab connected
- ✅ login shell with UTF-8 and colours
- ✅ Homebrew is on PATH

![TC-303: Local shell on this Mac](images/tc-303.webp)

## TC-304 Four sites in a grid, passwords from the Keychain vault

Apple silicon: **✅ Passed** · 10.0 s. Intel: **✅ Passed** · 16.9 s.

**Steps**

1. Save passwords in the vault
2. Open four sites
3. Choose Window > Grid

**Checked results**

- ✅ four site tabs logged in with passwords from the vault
- ✅ each tab shows its own site
- ✅ saved passwords are encrypted, never plain or base64
- ✅ the vault key is in the login Keychain
- ✅ secrets file readable only by the user

![TC-304: Four sites in a grid, passwords from the Keychain vault](images/tc-304.webp)

## TC-305 Multi-run on four hosts

Apple silicon: **✅ Passed** · 1.7 s. Intel: **✅ Passed** · 2.3 s.

**Steps**

1. Send one command to four hosts
2. Compare the results

**Checked results**

- ✅ one command on four hosts; the site that differs stands out

![TC-305: Multi-run on four hosts](images/tc-305.webp)

## TC-306 Transfer: SFTP upload, SCP fallback

Apple silicon: **✅ Passed** · 5.7 s. Intel: **✅ Passed** · 8.1 s.

**Steps**

1. Upload a file over SFTP
2. Upload to a server without SFTP with SCP

**Checked results**

- ✅ remote folder listed over SFTP
- ✅ 6 MB upload over SFTP is identical on the host
- ✅ a server without SFTP: DVSynq does not switch to SCP by itself, it says so
- ✅ download over SCP, chosen by the user, is identical

![TC-306: Transfer: SFTP upload, SCP fallback](images/tc-306.webp)

## TC-307 Save files from the native window

Apple silicon: **✅ Passed** · 1.9 s. Intel: **✅ Passed** · 2.4 s.

**Steps**

1. Press Command+S
2. Save the scrollback
3. Look for Show in Finder

**Checked results**

- ✅ Command+S saves the tab's output to Downloads
- ✅ Save scrollback writes a file
- ✅ a toast offers Show in Finder

![TC-307: Save files from the native window](images/tc-307.webp)

## TC-308 Tunnels with real traffic, busy port detection

Apple silicon: **✅ Passed** · 2.3 s. Intel: **✅ Passed** · 3.9 s.

**Steps**

1. Start a local and a SOCKS tunnel
2. Send traffic through both
3. Start one on a port that is in use

**Checked results**

- ✅ HTTP through a local forward (-L)
- ✅ HTTP through a SOCKS forward (-D)
- ✅ a port another program holds on all interfaces is reported busy
- ✅ the program holding it is named (lsof)
- ✅ the reason is in plain words

![TC-308: Tunnels with real traffic, busy port detection](images/tc-308.webp)

## TC-309 Pulse monitoring of Mac hosts

Apple silicon: **✅ Passed** · 3.1 s. Intel: **✅ Passed** · 4.1 s.

**Steps**

1. Choose Probe now for Mac hosts

**Checked results**

- ✅ load, CPU count, memory, disk and uptime read from a Mac host
- ✅ memory total matches the machine

![TC-309: Pulse monitoring of Mac hosts](images/tc-309.webp)

## TC-310 Local OCR reads a screenshot

Apple silicon: **✅ Passed** · 3.9 s. Intel: **✅ Passed** · 16.6 s.

**Steps**

1. Add a picture with text to Memory
2. Search for a word in it

**Checked results**

- ✅ text read from a screenshot, offline

![TC-310: Local OCR reads a screenshot](images/tc-310.webp)

## TC-311 Light, dark and brand themes

Apple silicon: **✅ Passed** · 3.7 s. Intel: **✅ Passed** · 4.9 s.

**Steps**

1. Switch through the themes

**Checked results**

- ✅ light theme applied
- ✅ dark theme applied
- ✅ brand theme applied

![TC-311: Light, dark and brand themes](images/tc-311.webp)

## TC-312 Native prompt: rename a tab

Apple silicon: **✅ Passed** · 4.0 s. Intel: **✅ Passed** · 4.3 s.

**Steps**

1. Rename a tab
2. Type the new name in the macOS prompt

**Checked results**

- ✅ text prompts work as native dialogs

![TC-312: Native prompt: rename a tab](images/tc-312.webp)

## TC-313 Dialogs from the macOS menu bar

Apple silicon: **✅ Passed** · 5.5 s. Intel: **✅ Passed** · 6.7 s.

**Steps**

1. Choose Settings, Vault, Network tools and About in the menu bar at the top of the screen

**Checked results**

- ✅ menu bar action opens settings
- ✅ settings: no Windows-only wording
- ✅ settings: fits without sideways scrolling
- ✅ settings: expected text
- ✅ menu bar action opens vault
- ✅ vault: no Windows-only wording
- ✅ vault: fits without sideways scrolling
- ✅ vault: expected text
- ✅ menu bar action opens network-tools
- ✅ network-tools: no Windows-only wording
- ✅ network-tools: fits without sideways scrolling
- ✅ menu bar action opens about
- ✅ about: no Windows-only wording
- ✅ about: fits without sideways scrolling
- ✅ about: expected text

![TC-313: Dialogs from the macOS menu bar](images/tc-313.webp)

## TC-314 Data survives a restart

Apple silicon: **✅ Passed** · 0.6 s. Intel: **✅ Passed** · 0.8 s.

**Steps**

1. Close the data folder
2. Open it again
3. Read a saved password

**Checked results**

- ✅ saved password decrypts after reopening the data folder
- ✅ sessions persist

![TC-314: Data survives a restart](images/tc-314.webp)

## TC-315 Screenshots: own window, terminal, pasteboard, PDF

Apple silicon: **✅ Passed** · 1.8 s. Intel: **✅ Passed** · 3.1 s.

**Steps**

1. Take a picture of the DVSynq window and of a terminal
2. Copy it to the pasteboard
3. Save it as PDF

**Checked results**

- ✅ DVSynq takes a picture of its own window
- ✅ the picture shows the page at full size
- ✅ Tools > Screenshot of this terminal opens the gallery
- ✅ Copy puts the picture on the Mac pasteboard as PNG and TIFF
- ✅ Save as PDF writes a PDF to Downloads

![TC-315: Screenshots: own window, terminal, pasteboard, PDF](images/tc-315.webp)

## TC-316 Export terminal output to a file chosen in the macOS panel

Apple silicon: **✅ Passed** · 3.6 s. Intel: **✅ Passed** · 6.7 s.

**Steps**

1. Export the output to a file
2. Choose the file in the macOS save panel

**Checked results**

- ✅ Choose… opens the macOS save panel
- ✅ the chosen path comes back into the window
- ✅ the terminal output is written there, with Mac line ends

![TC-316: Export terminal output to a file chosen in the macOS panel](images/tc-316.webp)

## TC-317 DVSynq Brain: approve a command (local test model)

Apple silicon: **✅ Passed** · 2.7 s. Intel: **✅ Passed** · 3.0 s.

**Steps**

1. Ask a question
2. Read the approval card
3. Press Option+Y

**Checked results**

- ✅ the command waits for approval
- ✅ Option+Y approves, as the button's hint says
- ✅ after approval it ran in the visible terminal and the answer uses its output

![TC-317: DVSynq Brain: approve a command (local test model)](images/tc-317.webp)

## TC-318 No page errors

Apple silicon: **✅ Passed** · 0.6 s. Intel: **✅ Passed** · 0.8 s.

**Steps**

1. Read the error list of the page after all steps

**Checked results**

- ✅ no JavaScript errors in the whole run
- ✅ app memory stays reasonable with 7 sessions

![TC-318: No page errors](images/tc-318.webp)
