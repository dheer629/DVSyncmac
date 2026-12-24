# Options compared with the system's own tools

[Test report](README.md) · 10 test cases

## TC-348 Settings, General: protocol, user, keepalive, logging, confirmation, file panel, latency

Apple silicon: **✅ Passed** · 20.2 s. Intel: **✅ Passed** · 19.8 s.

**Steps**

1. Change protocol, user, keepalive, logging and confirmation
2. Use a session

**Checked results**

- ✅ default protocol preselected in a new session
- ✅ keepalive left to the global value
- ✅ default user name used: no login prompt
- ✅ global keepalive of 1 s: packets on the idle line
- ✅ closing a connected tab asks first
- ✅ log all sessions, with a timestamp on every line
- ✅ file panel opens by itself when the option is on
- ✅ live latency measured

![TC-348: Settings, General: protocol, user, keepalive, logging, confirmation, file panel, latency](images/tc-348.webp)

## TC-349 Settings, Terminal: font, scrollback, cursor, copy on select, right click

Apple silicon: **✅ Passed** · 5.9 s. Intel: **✅ Passed** · 6.3 s.

**Steps**

1. Change font, scrollback, cursor and mouse options
2. Use a terminal

**Checked results**

- ✅ open tabs take font, size and cursor at once
- ✅ scrollback limited to 1000 lines
- ✅ copy on select
- ✅ right click pastes

![TC-349: Settings, Terminal: font, scrollback, cursor, copy on select, right click](images/tc-349.webp)

## TC-350 Settings, Highlighting: own rule, on and off

Apple silicon: **✅ Passed** · 5.5 s. Intel: **✅ Passed** · 6.3 s.

**Steps**

1. Add a rule
2. Switch highlighting off and on

**Checked results**

- ✅ own rule colours only the match (magenta)
- ✅ highlighting switched off: plain text

![TC-350: Settings, Highlighting: own rule, on and off](images/tc-350.webp)

## TC-351 Text workbench: every operation checked against the system's own tools

Apple silicon: **✅ Passed** · 5.6 s. Intel: **✅ Passed** · 7.8 s.

**Steps**

1. Run every operation
2. Compare with sort, uniq, tac, base64, sha256 and a YAML parser

**Checked results**

- ✅ Remove duplicates
- ✅ Remove blank lines
- ✅ Trim spaces
- ✅ Reverse lines
- ✅ Sort numeric
- ✅ Add line numbers
- ✅ Join lines with ,
- ✅ Split on , ; \|
- ✅ Align columns
- ✅ UPPER
- ✅ lower
- ✅ Title Case
- ✅ Base64 encode
- ✅ Base64 decode
- ✅ URL encode
- ✅ URL decode
- ✅ Hex dump
- ✅ Strip ANSI / colours
- ✅ HTML escape
- ✅ SHA-256
- ✅ Error / warning lines
- ✅ IP addresses
- ✅ URLs
- ✅ K8s pod names
- ✅ Hostnames / FQDNs
- ✅ Numbers
- ✅ Epoch → date
- ✅ Date → epoch
- ✅ Sort A→Z keeps the final newline at the end
- ✅ Sort Z→A
- ✅ Count duplicates agrees with sort \| uniq -c
- ✅ JSON pretty: same data, 64-bit number exact
- ✅ JSON minify
- ✅ JSON → YAML: a YAML parser reads back the same data
- ✅ JWT decode with expiry
- ✅ Stats counts like wc
- ✅ bad input: message, no crash
- ✅ find / replace with groups
- ✅ column 2, like awk
- ✅ all 36 operations covered

![TC-351: Text workbench: every operation checked against the system's own tools](images/tc-351.webp)

## TC-352 Filter lines: every option compared with grep

Apple silicon: **✅ Passed** · 9.5 s. Intel: **✅ Passed** · 10.5 s.

**Steps**

1. Use every option
2. Compare with grep

**Checked results**

- ✅ regex, any case = grep -iE
- ✅ match case = grep -E
- ✅ plain text: . and ? are not special
- ✅ invert = grep -v
- ✅ context 1 = grep -C1
- ✅ remove duplicates, line numbers
- ✅ all tabs, each with its own heading
- ✅ broken pattern: message
- ✅ Save .txt

![TC-352: Filter lines: every option compared with grep](images/tc-352.webp)

## TC-353 Compare: every option, checked with diff

Apple silicon: **✅ Passed** · 3.0 s. Intel: **✅ Passed** · 3.5 s.

**Steps**

1. Use every option
2. Compare with diff

**Checked results**

- ✅ exact comparison = diff -u
- ✅ ignore whitespace
- ✅ ignore numbers and ages
- ✅ ignore case
- ✅ Copy unified diff
- ✅ Save .diff

![TC-353: Compare: every option, checked with diff](images/tc-353.webp)

## TC-354 Regex tester: flags, groups, grep command that really works

Apple silicon: **✅ Passed** · 2.8 s. Intel: **✅ Passed** · 3.2 s.

**Steps**

1. Use every flag
2. Run the copied grep command

**Checked results**

- ✅ i: ignore case
- ✅ m: ^ at every line
- ✅ s: . matches line breaks
- ✅ groups and named groups in the table
- ✅ the copied grep command finds the same lines

![TC-354: Regex tester: flags, groups, grep command that really works](images/tc-354.webp)

## TC-355 Network tools: all six

Apple silicon: **✅ Passed** · 6.6 s. Intel: **✅ Passed** · 7.1 s.

**Steps**

1. Run all six tools on open and closed ports

**Checked results**

- ✅ TCP check on an open port shows the SSH banner
- ✅ TCP check on a closed port
- ✅ port scan with a range
- ✅ DNS lookup
- ✅ DNS lookup of a name that does not exist
- ✅ ping runs in a terminal you can see
- ✅ which process uses a local port: DVSynq finds itself
- ✅ find a free port: it really is free

![TC-355: Network tools: all six](images/tc-355.webp)

## TC-356 Snippets, palette, command history, articles, scripts, log start / stop

Apple silicon: **✅ Passed** · 12.7 s. Intel: **✅ Passed** · 13.1 s.

**Steps**

1. Save a snippet and run it from the palette
2. Search the history
3. Write an article
4. Run a script
5. Start and stop a log

**Checked results**

- ✅ new snippet saved and pinned to the button bar
- ✅ started from the command palette, both lines run
- ✅ command history: search, and unique only
- ✅ clear history asks, then empties it
- ✅ article written in the app is searchable
- ✅ Python script: opens a session, runs a command, shows the result
- ✅ script deleted
- ✅ logging started and stopped from the menu; the log is listed

![TC-356: Snippets, palette, command history, articles, scripts, log start / stop](images/tc-356.webp)

## TC-357 Every entry of every menu

Apple silicon: **✅ Passed** · 22.1 s. Intel: **✅ Passed** · 22.2 s.

**Steps**

1. Start every entry of every menu
2. Look for errors

**Checked results**

- ✅ File menu: 13 entries, none fails
- ✅ Edit menu: 15 entries, none fails
- ✅ Session menu: 14 entries, none fails
- ✅ Window menu: 11 entries, none fails
- ✅ View menu: 23 entries, none fails
- ✅ Tools menu: 17 entries, none fails
- ✅ Ai menu: 6 entries, none fails
- ✅ Help menu: 6 entries, none fails
- ✅ 94 entries started

![TC-357: Every entry of every menu](images/tc-357.webp)
