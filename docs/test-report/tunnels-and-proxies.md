# Tunnels and proxies

[Test report](README.md) · 27 test cases

## TC-159 Create -L tunnel in the UI (Find free port)

Apple silicon: **✅ Passed** · 2.1 s. Intel: **✅ Passed** · 2.3 s.

**Steps**

1. Choose New tunnel
2. Press Find free
3. Save and start
4. Send traffic

**Checked results**

- ✅ -L tunnel running; real sshd banner through it

![TC-159: Create -L tunnel in the UI (Find free port)](images/tc-159.webp)

## TC-160 Create SOCKS5 (-D) tunnel

Apple silicon: **✅ Passed** · 2.0 s. Intel: **✅ Passed** · 2.1 s.

**Steps**

1. Create a dynamic tunnel
2. Fetch a page through it

**Checked results**

- ✅ SOCKS5 CONNECT through -D reaches real sshd

![TC-160: Create SOCKS5 (-D) tunnel](images/tc-160.webp)

## TC-161 Tunnel manager overview

Apple silicon: **✅ Passed** · 0.7 s. Intel: **✅ Passed** · 0.8 s.

**Steps**

1. Open the tunnel panel
2. Look at every tunnel

**Checked results**

- ✅ tunnel list shows running + failed tunnels

![TC-161: Tunnel manager overview](images/tc-161.webp)

## TC-162 Tunnel Doctor on real hardened sshd (AllowTcpForwarding no)

Apple silicon: **✅ Passed** · 3.5 s. Intel: **✅ Passed** · 3.2 s.

**Steps**

1. Start a tunnel on a server that forbids forwarding
2. Read the diagnosis

**Checked results**

- ✅ no open tab: shows the server's answer and says the server side was not checked
- ✅ nothing signed in behind the scenes
- ✅ start refused by live probe -> Tunnel Doctor opened automatically
- ✅ root cause: AllowTcpForwarding (live probe on real sshd)
- ✅ fix offered with impact warning

![TC-162: Tunnel Doctor on real hardened sshd (AllowTcpForwarding no)](images/tc-162.webp)

## TC-163 Tunnel Doctor: port in use -> Apply fix

Apple silicon: **✅ Passed** · 3.0 s. Intel: **✅ Passed** · 3.3 s.

**Steps**

1. Start a tunnel on a used port
2. Apply the proposed fix

**Checked results**

- ✅ port conflict diagnosed + fix applied after confirm
- ✅ tunnel restarted on the free port and works

![TC-163: Tunnel Doctor: port in use -> Apply fix](images/tc-163.webp)

## TC-164 PuTTY session: -L, -D (SOCKS5), -R tunnels carry real traffic

Apple silicon: **✅ Passed** · 3.7 s. Intel: **✅ Passed** · 3.9 s.

**Steps**

1. Open an imported PuTTY session with three forwards
2. Send traffic through each

**Checked results**

- ✅ password asked in the terminal for the imported PuTTY session; connected to real sshd
- ✅ PuTTY: 3 tunnels started with the tab
- ✅ PuTTY: -L 49518 -> web server through SSH
- ✅ PuTTY: -D 49519 SOCKS5 CONNECT -> web server
- ✅ PuTTY: -R 49520 on the SSH server -> back to this PC
- ✅ PuTTY: live connection counters (each tunnel used once)
- ✅ PuTTY: Tunnels panel lists them under 'Running inside tabs'
- ✅ PuTTY: status bar shows 3 tunnel(s)

![TC-164: PuTTY session: -L, -D (SOCKS5), -R tunnels carry real traffic](images/tc-164.webp)

## TC-165 Change Settings on an open tab: add and remove a forward live

Apple silicon: **✅ Passed** · 2.5 s. Intel: **✅ Passed** · 3.1 s.

**Steps**

1. Open Change Settings
2. Add a forward
3. Remove it

**Checked results**

- ✅ Tunnels page marks the forwards running on this connection
- ✅ Check tunnels: L forwards verified through the server, D and R listed
- ✅ Apply started L49542 on the open connection (real traffic)
- ✅ the change was saved to the session
- ✅ Remove + Apply stopped it again

![TC-165: Change Settings on an open tab: add and remove a forward live](images/tc-165.webp)

## TC-166 SuperPuTTY session using a PuTTY saved session: same tunnels work

Apple silicon: **✅ Passed** · 6.8 s. Intel: **✅ Passed** · 6.5 s.

**Steps**

1. Open a SuperPuTTY session that loads a PuTTY session
2. Send traffic

**Checked results**

- ✅ closing the tab stops its tunnels (port freed)
- ✅ SuperPuTTY session connected
- ✅ SuperPuTTY (via PuTTY session): 3 tunnels started with the tab
- ✅ SuperPuTTY (via PuTTY session): -L 49518 -> web server through SSH
- ✅ SuperPuTTY (via PuTTY session): -D 49519 SOCKS5 CONNECT -> web server
- ✅ SuperPuTTY (via PuTTY session): -R 49520 on the SSH server -> back to this PC
- ✅ SuperPuTTY (via PuTTY session): live connection counters (each tunnel used once)
- ✅ SuperPuTTY (via PuTTY session): Tunnels panel lists them under 'Running inside tabs'
- ✅ SuperPuTTY (via PuTTY session): status bar shows 3 tunnel(s)

![TC-166: SuperPuTTY session using a PuTTY saved session: same tunnels work](images/tc-166.webp)

## TC-167 SuperPuTTY ExtraArgs (-L -D -R) tunnels carry real traffic

Apple silicon: **✅ Passed** · 3.5 s. Intel: **✅ Passed** · 3.7 s.

**Steps**

1. Open a session with -L, -D and -R in ExtraArgs
2. Send traffic

**Checked results**

- ✅ SuperPuTTY ExtraArgs session connected
- ✅ ExtraArgs: 3 tunnels started with the tab
- ✅ ExtraArgs: -L 49522 -> web server through SSH
- ✅ ExtraArgs: -D 49523 SOCKS5 CONNECT -> web server
- ✅ ExtraArgs: -R 49524 on the SSH server -> back to this PC
- ✅ ExtraArgs: live connection counters (each tunnel used once)
- ✅ ExtraArgs: Tunnels panel lists them under 'Running inside tabs'
- ✅ ExtraArgs: status bar shows 3 tunnel(s)

![TC-167: SuperPuTTY ExtraArgs (-L -D -R) tunnels carry real traffic](images/tc-167.webp)

## TC-168 PuTTY session on hardened sshd: refused forward reported + Tunnel Doctor

Apple silicon: **✅ Passed** · 6.2 s. Intel: **✅ Passed** · 6.5 s.

**Steps**

1. Open the session on a server that forbids forwarding

**Checked results**

- ✅ hardened sshd session connects (shell works)
- ✅ forward refused by AllowTcpForwarding no is reported as a notification when used, not silent
- ✅ nothing is written into the shell session
- ✅ the tunnel shows the refusal as its error
- ✅ Tunnel Doctor opens and names AllowTcpForwarding as root cause
- ✅ Doctor offers a fix with an impact warning

![TC-168: PuTTY session on hardened sshd: refused forward reported + Tunnel Doctor](images/tc-168.webp)

## TC-169 Saved tunnel (Tunnels panel) using an imported PuTTY session

Apple silicon: **✅ Passed** · 2.7 s. Intel: **✅ Passed** · 2.9 s.

**Steps**

1. Create a tunnel through an imported session
2. Send traffic

**Checked results**

- ✅ password saved at first connect is reused (no prompt)
- ✅ saved tunnel on an imported session (own SSH connection) works

![TC-169: Saved tunnel (Tunnels panel) using an imported PuTTY session](images/tc-169.webp)

## TC-170 Tunnel overview after all imports

Apple silicon: **✅ Passed** · 0.6 s. Intel: **✅ Passed** · 0.6 s.

**Steps**

1. Look at all tunnels after the imports

**Checked results**

- ✅ overview: saved + per-tab tunnels visible

![TC-170: Tunnel overview after all imports](images/tc-170.webp)

## TC-171 -L, -D (by IP and by name) and -R carry real traffic

Apple silicon: **✅ Passed** · 1.2 s. Intel: **✅ Passed** · 1.4 s.

**Steps**

1. Open a gateway with local, dynamic and remote forwards
2. Send traffic by address and by name

**Checked results**

- ✅ gateway connected with its three forwards running
- ✅ -L 49604 -> web server through SSH
- ✅ -D 49603 SOCKS5 by IP
- ✅ -D SOCKS5 by host name (resolved on the server side)
- ✅ -D to a closed port: SOCKS error returned, listener stays up
- ✅ -R 49606: the server reaches back to this PC

## TC-172 Data integrity (32 MB) and 30 parallel connections

Apple silicon: **✅ Passed** · 4.2 s. Intel: **✅ Passed** · 23.8 s.

**Steps**

1. Copy 32 MB through a tunnel
2. Open 30 connections at once
3. Compare checksums

**Checked results**

- ✅ 32 MB through -L: SHA-256 identical (15.8 MB/s)
- ✅ 32 MB through -D SOCKS5: SHA-256 identical
- ✅ 30 parallel connections through -L all answered correctly
- ✅ 30 parallel SOCKS5 connections all answered correctly
- ✅ connection counters count every use

## TC-173 Session behind another session's SOCKS tunnel (gateway opened first automatically)

Apple silicon: **✅ Passed** · 2.4 s. Intel: **✅ Passed** · 2.2 s.

**Steps**

1. Open a session whose proxy is another session's tunnel

**Checked results**

- ✅ gateway closed: its SOCKS port is free again
- ✅ opening the site session connects the gateway first (it provides the SOCKS proxy)
- ✅ the site session connects through the gateway's -D proxy
- ✅ the site's own -L works through the chain (PC -> SOCKS -> gateway -> site -> web)
- ✅ Check tunnels: proxy reachable and provided by the gateway session
- ✅ Check tunnels: the site's -L reaches its destination

## TC-174 Missing proxy provider is explained

Apple silicon: **✅ Passed** · 3.1 s. Intel: **✅ Passed** · 3.1 s.

**Steps**

1. Open a session whose proxy nobody provides

**Checked results**

- ✅ proxy port nobody provides: clear message naming the missing forward, no hang

## TC-175 HTTP CONNECT proxy

Apple silicon: **✅ Passed** · 0.6 s. Intel: **✅ Passed** · 2.4 s.

**Steps**

1. Connect through an HTTP proxy

**Checked results**

- ✅ connected through an HTTP CONNECT proxy
- ✅ -L of a proxied session works

## TC-176 Jump host carries the target's forwards

Apple silicon: **✅ Passed** · 1.2 s. Intel: **✅ Passed** · 1.5 s.

**Steps**

1. Connect through a jump host
2. Use the target's forwards

**Checked results**

- ✅ connected through the jump host (shared gateway connection)
- ✅ -L of the target behind the jump host works

## TC-177 Forwards over a key-only server with a PuTTY .ppk key (EC2 style)

Apple silicon: **✅ Passed** · 1.4 s. Intel: **✅ Passed** · 1.7 s.

**Steps**

1. Connect with a .ppk key
2. Send traffic through the forwards

**Checked results**

- ✅ key-only server with a .ppk key: connected, three forwards running
- ✅ -L over the .ppk session
- ✅ -D over the .ppk session
- ✅ -R over the .ppk session

## TC-178 Forwarding refused by the server is reported

Apple silicon: **✅ Passed** · 2.6 s. Intel: **✅ Passed** · 2.7 s.

**Steps**

1. Ask for a forward that the server refuses

**Checked results**

- ✅ server with AllowTcpForwarding no: Check tunnels marks the -L failed with the reason
- ✅ the shell session itself stays usable

## TC-179 Busy local port: reported, the other forwards still start

Apple silicon: **✅ Passed** · 0.6 s. Intel: **✅ Passed** · 0.8 s.

**Steps**

1. Occupy one of the ports
2. Connect

**Checked results**

- ✅ busy local port: '1 of 2 port forwards not started' with the reason
- ✅ the other forward still runs

## TC-180 Saved tunnels: free port pick, stop and restart

Apple silicon: **✅ Passed** · 2.0 s. Intel: **✅ Passed** · 3.4 s.

**Steps**

1. Create a tunnel on a free port
2. Stop it
3. Start it again

**Checked results**

- ✅ saved tunnel with port 0 picks a free port and keeps it
- ✅ saved tunnel carries traffic
- ✅ stop frees the port
- ✅ start again on the same port works

## TC-181 Change Settings adds and removes a forward live

Apple silicon: **✅ Passed** · 1.0 s. Intel: **✅ Passed** · 1.0 s.

**Steps**

1. Add and remove a forward on an open session

**Checked results**

- ✅ Change Settings: a new -L starts on the open tab
- ✅ Change Settings: removing it stops it and frees the port

## TC-182 Reconnect restarts every forward

Apple silicon: **✅ Passed** · 1.7 s. Intel: **✅ Passed** · 7.2 s.

**Steps**

1. Reconnect
2. Send traffic through every forward

**Checked results**

- ✅ reconnect: new connection, forwards restarted
- ✅ -L works after reconnect
- ✅ -D works after reconnect
- ✅ -R works after reconnect

## TC-183 IPv6 loopback listener

Apple silicon: **✅ Passed** · 0.0 s. Intel: **✅ Passed** · 0.0 s.

**Steps**

1. Listen on ::1
2. Connect to it

**Checked results**

- ✅ -L listening on IPv6 loopback [::1]

## TC-184 Closing tabs frees all ports (local and on the server)

Apple silicon: **✅ Passed** · 0.3 s. Intel: **✅ Passed** · 0.5 s.

**Steps**

1. Close the tabs
2. Check the ports here and on the server

**Checked results**

- ✅ closing the tabs frees every local forward port
- ✅ the server-side -R listener is gone too

## TC-185 Open session: forwards list, Check tunnels now, delete a tunnel, export

Apple silicon: **✅ Passed** · 11.7 s. Intel: **✅ Passed** · 11.5 s.

**Steps**

1. Open the forwards of a connected session
2. Choose Check tunnels now
3. Delete a saved tunnel in the panel
4. Export the sessions as JSON and as an OpenSSH config

**Checked results**

- ✅ Change Settings shows the forward as running
- ✅ Check tunnels now tests it
- ✅ a saved tunnel is deleted after a question
- ✅ export of the sessions only: JSON
- ✅ export of the sessions only: OpenSSH config

![TC-185: Open session: forwards list, Check tunnels now, delete a tunnel, export](images/tc-185.webp)
