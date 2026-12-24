# Every PuTTY setting

[Test report](README.md) · 29 test cases

## TC-319 Session: save, filter, load, delete, folder, colour, notes

Apple silicon: **✅ Passed** · 4.3 s. Intel: **✅ Passed** · 4.7 s.

**Steps**

1. Save a session with folder, colour and notes
2. Filter the list
3. Load and delete it

**Checked results**

- ✅ Save stores name, folder, tab colour and notes
- ✅ filter finds it, Load brings all of it back
- ✅ Delete asks, then removes the saved session

![TC-319: Session: save, filter, load, delete, folder, colour, notes](images/tc-319.webp)

## TC-320 Session: close window on exit (always, never, only on clean exit)

Apple silicon: **✅ Passed** · 17.0 s. Intel: **✅ Passed** · 17.4 s.

**Steps**

1. Set Always, Never and Only on clean exit in turn
2. Leave the shell with and without an error

**Checked results**

- ✅ always, exit code 3: tab closes
- ✅ clean, exit code 0: tab closes
- ✅ clean, exit code 3: tab stays
- ✅ never, exit code 0: tab stays

![TC-320: Session: close window on exit (always, never, only on clean exit)](images/tc-320.webp)

## TC-321 Logging: all session output to a file

Apple silicon: **✅ Passed** · 2.9 s. Intel: **✅ Passed** · 3.1 s.

**Steps**

1. Turn logging on
2. Run commands
3. Read the log file

**Checked results**

- ✅ everything the server sent is in the log file

![TC-321: Logging: all session output to a file](images/tc-321.webp)

## TC-322 Terminal: implicit CR in LF, keyword highlighting

Apple silicon: **✅ Passed** · 12.9 s. Intel: **✅ Passed** · 14.2 s.

**Steps**

1. Switch the options on and off
2. Look at the output

**Checked results**

- ✅ implicit CR in every LF on: next line starts at column 0
- ✅ implicit CR in every LF off: next line starts at column 6
- ✅ keyword highlighting on: ERROR is coloured
- ✅ keyword highlighting off: plain text

![TC-322: Terminal: implicit CR in LF, keyword highlighting](images/tc-322.webp)

## TC-323 Terminal: local echo auto / on / off on real telnet negotiation

Apple silicon: **✅ Passed** · 12.0 s. Intel: **✅ Passed** · 12.7 s.

**Steps**

1. Connect to servers with and without echo
2. Type with Auto, On and Off

**Checked results**

- ✅ server does not echo, local echo auto: typing is shown once
- ✅ server does not echo, local echo auto: the server got the line
- ✅ server echoes, local echo auto: typing is shown once
- ✅ server echoes, local echo auto: the server got the line
- ✅ server does not echo, local echo on: typing is shown once
- ✅ server does not echo, local echo on: the server got the line
- ✅ server does not echo, local echo off: typing is hidden
- ✅ server does not echo, local echo off: the server got the line

![TC-323: Terminal: local echo auto / on / off on real telnet negotiation](images/tc-323.webp)

## TC-324 Keyboard: the Backspace key

Apple silicon: **✅ Passed** · 8.1 s. Intel: **✅ Passed** · 10.0 s.

**Steps**

1. Choose Control-? and Control-H
2. Read what the server receives

**Checked results**

- ✅ Backspace set to Control-?: the server receives 0x7f
- ✅ Backspace set to ctrl-h: the server receives 0x08

![TC-324: Keyboard: the Backspace key](images/tc-324.webp)

## TC-325 Bell: none, visual, beep

Apple silicon: **✅ Passed** · 39.5 s. Intel: **✅ Passed** · 40.0 s.

**Steps**

1. Choose each bell
2. Ring it from the server

**Checked results**

- ✅ none: nothing happens
- ✅ visual: tab flashes
- ✅ sound: beep plays

![TC-325: Bell: none, visual, beep](images/tc-325.webp)

## TC-326 Features: bracketed paste, title set by the server

Apple silicon: **✅ Passed** · 12.7 s. Intel: **✅ Passed** · 13.9 s.

**Steps**

1. Switch the features off and on
2. Paste text
3. Set the title from the server

**Checked results**

- ✅ bracketed paste disabled: plain text is sent
- ✅ server title allowed: the tab is renamed
- ✅ bracketed paste left on: the server sees the markers
- ✅ server title not allowed: the tab keeps its name

![TC-326: Features: bracketed paste, title set by the server](images/tc-326.webp)

## TC-327 Window: columns, rows, scrollback, title, automatic size

Apple silicon: **✅ Passed** · 7.4 s. Intel: **✅ Passed** · 9.1 s.

**Steps**

1. Set columns, rows and scrollback
2. Ask the server for the size
3. Resize while connecting

**Checked results**

- ✅ the server sees 100 columns and 20 rows
- ✅ window title shown on the tab
- ✅ scrollback keeps 200 lines plus the screen
- ✅ 0 x 0: the terminal follows the window size

![TC-327: Window: columns, rows, scrollback, title, automatic size](images/tc-327.webp)

## TC-328 Appearance and Colours: font, size, cursor, blink, scheme

Apple silicon: **✅ Passed** · 4.8 s. Intel: **✅ Passed** · 5.9 s.

**Steps**

1. Set font, size, cursor, blinking and colour scheme
2. Open the session

**Checked results**

- ✅ font and size used on screen
- ✅ cursor is an underline that does not blink
- ✅ colour scheme of this session only
- ✅ other sessions keep the global look

![TC-328: Appearance and Colours: font, size, cursor, blink, scheme](images/tc-328.webp)

## TC-329 Behaviour: warn before closing

Apple silicon: **✅ Passed** · 5.0 s. Intel: **✅ Passed** · 7.7 s.

**Steps**

1. Turn the warning on
2. Close the tab

**Checked results**

- ✅ warn before closing on: asks, and No keeps the tab
- ✅ warn before closing off: closes at once

![TC-329: Behaviour: warn before closing](images/tc-329.webp)

## TC-330 Translation: all 8 character sets, both directions

Apple silicon: **✅ Passed** · 33.4 s. Intel: **✅ Passed** · 37.8 s.

**Steps**

1. Choose each character set
2. Send and receive its characters

**Checked results**

- ✅ utf-8: € is shown and sent as the right bytes
- ✅ latin-1: é is shown and sent as the right bytes
- ✅ cp1252: € is shown and sent as the right bytes
- ✅ cp437: ═ is shown and sent as the right bytes
- ✅ cp850: ß is shown and sent as the right bytes
- ✅ koi8-r: Я is shown and sent as the right bytes
- ✅ shift_jis: 日 is shown and sent as the right bytes
- ✅ gb18030: 中 is shown and sent as the right bytes

![TC-330: Translation: all 8 character sets, both directions](images/tc-330.webp)

## TC-331 Selection: right mouse button, copy on select

Apple silicon: **✅ Passed** · 8.4 s. Intel: **✅ Passed** · 9.4 s.

**Steps**

1. Switch both options
2. Select text and right-click

**Checked results**

- ✅ copy on select on
- ✅ right mouse button pastes
- ✅ Shift + right click still opens the menu
- ✅ copy on select off
- ✅ right mouse button opens the menu

![TC-331: Selection: right mouse button, copy on select](images/tc-331.webp)

## TC-332 Connection: seconds between keepalives, 0 = off

Apple silicon: **✅ Passed** · 21.4 s. Intel: **✅ Passed** · 22.4 s.

**Steps**

1. Set a keepalive of 1 second and of 0
2. Count packets on the idle line

**Checked results**

- ✅ keepalive every second: packets on the idle line
- ✅ 0 = off: the idle line stays silent
- ✅ telnet: NOP sent as keepalive

![TC-332: Connection: seconds between keepalives, 0 = off](images/tc-332.webp)

## TC-333 Connection: automatic reconnect, Nagle's algorithm

Apple silicon: **✅ Passed** · 9.7 s. Intel: **✅ Passed** · 9.8 s.

**Steps**

1. Cut the connection
2. Wait for the reconnect
3. Switch Nagle's algorithm

**Checked results**

- ✅ line cut: reconnects by itself
- ✅ and the terminal works again
- ✅ TCP_NODELAY set on the socket
- ✅ TCP_NODELAY not set on the socket

![TC-333: Connection: automatic reconnect, Nagle's algorithm](images/tc-333.webp)

## TC-334 Data: login name, terminal type, environment variables

Apple silicon: **✅ Passed** · 12.6 s. Intel: **✅ Passed** · 12.7 s.

**Steps**

1. Set user, terminal type and variables
2. Read them on the server

**Checked results**

- ✅ terminal type, both environment variables and the login name reach the server

![TC-334: Data: login name, terminal type, environment variables](images/tc-334.webp)

## TC-335 Proxy: SOCKS4, SOCKS5, HTTP, Telnet, local command, exclusions, test button

Apple silicon: **✅ Passed** · 22.2 s. Intel: **✅ Passed** · 25.0 s.

**Steps**

1. Connect through a real proxy of each type
2. Exclude hosts
3. Use the test button

**Checked results**

- ✅ SOCKS4: connected through the proxy
- ✅ SOCKS5: connected through the proxy
- ✅ HTTP: connected through the proxy
- ✅ TELNET: connected through the proxy
- ✅ proxy user name sent
- ✅ local proxy command carries the connection
- ✅ excluded address connects directly
- ✅ local addresses skip the proxy unless ticked
- ✅ telnet sessions use the proxy too
- ✅ raw sessions use the proxy too
- ✅ Test proxy now: ✔ with the right password, ✖ with a wrong one

![TC-335: Proxy: SOCKS4, SOCKS5, HTTP, Telnet, local command, exclusions, test button](images/tc-335.webp)

## TC-336 Proxy: SSH jump host

Apple silicon: **✅ Passed** · 4.3 s. Intel: **✅ Passed** · 5.6 s.

**Steps**

1. Connect through a jump host

**Checked results**

- ✅ connected to the target through the jump host's SSH channel

![TC-336: Proxy: SSH jump host](images/tc-336.webp)

## TC-337 SSH: compression measured on the wire, algorithm lists

Apple silicon: **✅ Passed** · 6.9 s. Intel: **✅ Passed** · 9.2 s.

**Steps**

1. Measure the bytes on the wire with and without compression
2. Limit the algorithms

**Checked results**

- ✅ server and client agreed on zlib@openssh.com
- ✅ server and client agreed on none
- ✅ 240 KB of text: 21 KB on the wire with compression, 257 KB without
- ✅ algorithm pages list what is really offered

![TC-337: SSH: compression measured on the wire, algorithm lists](images/tc-337.webp)

## TC-338 Auth: saved password, SSH agent, agent forwarding, vault identity

Apple silicon: **✅ Passed** · 11.5 s. Intel: **✅ Passed** · 13.7 s.

**Steps**

1. Sign in with a password, an agent key and a vault identity
2. Forward the agent

**Checked results**

- ✅ password saved in the session: no question asked
- ✅ the saved password is not readable in the file
- ✅ SSH agent: logged in with the key held by the agent
- ✅ agent forwarding on: the server can use the key
- ✅ agent forwarding off: no agent on the server
- ✅ identity from the vault: user and password filled in

![TC-338: Auth: saved password, SSH agent, agent forwarding, vault identity](images/tc-338.webp)

## TC-339 Host keys: recorded, and a changed key is refused

Apple silicon: **✅ Passed** · 2.8 s. Intel: **✅ Passed** · 3.7 s.

**Steps**

1. Connect
2. Replace the server's key
3. Connect again

**Checked results**

- ✅ new host key recorded on first connect
- ✅ changed host key: refused, with a clear warning

![TC-339: Host keys: recorded, and a changed key is refused](images/tc-339.webp)

## TC-340 X11 forwarding to an X server with cookie authentication

Apple silicon: **✅ Passed** · 8.7 s. Intel: **✅ Passed** · 10.1 s.

**Steps**

1. Start an X server that checks its cookie
2. Run a program on the server

**Checked results**

- ✅ a program on the server draws on this computer's X server, which checks the cookie
- ✅ no X server running: said in the terminal

![TC-340: X11 forwarding to an X server with cookie authentication](images/tc-340.webp)

## TC-341 Tunnels: local and remote ports, connections from other hosts

Apple silicon: **✅ Passed** · 7.2 s. Intel: **✅ Passed** · 8.2 s.

**Steps**

1. Allow connections from other hosts for both directions
2. Send traffic

**Checked results**

- ✅ local and remote port, other hosts not allowed: loopback yes, network address no
- ✅ local and remote port, other hosts allowed: loopback yes, network address yes

![TC-341: Tunnels: local and remote ports, connections from other hosts](images/tc-341.webp)

## TC-342 Automation: logon actions and remote commands

Apple silicon: **✅ Passed** · 2.6 s. Intel: **✅ Passed** · 3.0 s.

**Steps**

1. Set expect and send steps and a startup command
2. Connect

**Checked results**

- ✅ logon actions wait for the prompt, then type
- ✅ remote commands run in order after login

![TC-342: Automation: logon actions and remote commands](images/tc-342.webp)

## TC-343 Serial: line, speed, data bits, parity, stop bits, flow control

Apple silicon: **✅ Passed** · 2.9 s. Intel: **✅ Passed** · 3.1 s.

**Steps**

1. Set speed, bits, parity and flow control on a virtual serial line

**Checked results**

- ✅ serial line opened
- ✅ speed, data bits, parity, stop bits and flow control handed to the port
- ✅ the line itself runs at 9600 baud
- ✅ both directions work

![TC-343: Serial: line, speed, data bits, parity, stop bits, flow control](images/tc-343.webp)

## TC-344 Telnet and Raw TCP

Apple silicon: **✅ Passed** · 3.6 s. Intel: **✅ Passed** · 4.2 s.

**Steps**

1. Connect with both
2. Type a line

**Checked results**

- ✅ HTTP typed by hand into a raw connection is answered
- ✅ typed text is visible (local echo auto)
- ✅ telnet: terminal type and window size negotiated

![TC-344: Telnet and Raw TCP](images/tc-344.webp)

## TC-345 Local shell: shell and environment

Apple silicon: **✅ Passed** · 2.7 s. Intel: **✅ Passed** · 2.6 s.

**Steps**

1. Choose a shell and variables
2. Open it

**Checked results**

- ✅ chosen shell and environment used

![TC-345: Local shell: shell and environment](images/tc-345.webp)

## TC-346 Change Settings on an open session

Apple silicon: **✅ Passed** · 3.7 s. Intel: **✅ Passed** · 4.3 s.

**Steps**

1. Change font, colours and tunnels while connected
2. Apply

**Checked results**

- ✅ font size, colours and title change at once
- ✅ character set changes on the open connection

![TC-346: Change Settings on an open session](images/tc-346.webp)

## TC-347 Import of a PuTTY session with every setting changed

Apple silicon: **✅ Passed** · 14.0 s. Intel: **✅ Passed** · 14.1 s.

**Steps**

1. Import a .reg file with every setting changed
2. Compare each field

**Checked results**

- ✅ all 20 settings of a PuTTY session survive the import
- ✅ serial settings too
- ✅ and work when it is opened

![TC-347: Import of a PuTTY session with every setting changed](images/tc-347.webp)
