# Terminal

[Test report](README.md) · 31 test cases

## TC-097 Two real SSH tabs with output

Apple silicon: **✅ Passed** · 5.5 s. Intel: **✅ Passed** · 8.2 s.

**Steps**

1. Open two sessions
2. Print sample output

**Checked results**

- ✅ ALPHA-gw: real SSH tab connected with sample output
- ✅ BRAVO-gw: real SSH tab connected with sample output
- ✅ format bar is visible above the terminal

![TC-097: Two real SSH tabs with output](images/tc-097.webp)

## TC-098 Keyword highlighting on a real log

Apple silicon: **✅ Passed** · 0.5 s. Intel: **✅ Passed** · 0.6 s.

**Steps**

1. Print a real log
2. Look at errors, warnings and addresses

**Checked results**

- ✅ ERROR highlighted red (SecureCRT keyword rules)
- ✅ WARN highlighted yellow

![TC-098: Keyword highlighting on a real log](images/tc-098.webp)

## TC-099 Terminal fits above the command bar (no hidden last line)

Apple silicon: **✅ Passed** · 3.4 s. Intel: **✅ Passed** · 3.6 s.

**Steps**

1. Open the bars at the bottom
2. Look at the last line

**Checked results**

- ✅ 1600x940: last terminal row is above the command bar and the view is on the newest line
- ✅ 1366x768: last terminal row is above the command bar and the view is on the newest line
- ✅ 1920x1050: last terminal row is above the command bar and the view is on the newest line
- ✅ scrollback defaults to 100,000 lines

![TC-099: Terminal fits above the command bar (no hidden last line)](images/tc-099.webp)

## TC-100 Active tab stands out; background output is flagged

Apple silicon: **✅ Passed** · 1.6 s. Intel: **✅ Passed** · 1.7 s.

**Steps**

1. Open several tabs
2. Let a background tab print text

**Checked results**

- ✅ current tab has a distinct surface, explicit label and 7:1 text contrast
- ✅ window title names the session you are in
- ✅ background tab with new output gets the activity marker
- ✅ the marker clears when you switch to it

![TC-100: Active tab stands out; background output is flagged](images/tc-100.webp)

## TC-101 Tab menu: every entry

Apple silicon: **✅ Passed** · 11.4 s. Intel: **✅ Passed** · 14.7 s.

**Steps**

1. Right-click a tab
2. Use every entry

**Checked results**

- ✅ Tab menu > Change Settings
- ✅ Tab menu > Tunnels…
- ✅ Tab menu > Check tunnels
- ✅ Tab menu > Export output
- ✅ Tab menu > Rename
- ✅ Tab menu > Record macro
- ✅ Tab menu > Stop macro recording
- ✅ Tab menu > Start logging
- ✅ Tab menu > Screenshot
- ✅ Tab menu > Open SFTP
- ✅ Tab menu > Ask AI
- ✅ Tab menu > Duplicate
- ✅ Tab menu > Reconnect
- ✅ Tab menu > Close others
- ✅ Tab menu > Close

![TC-101: Tab menu: every entry](images/tc-101.webp)

## TC-102 Terminal menu: every entry, right-click paste

Apple silicon: **✅ Passed** · 7.9 s. Intel: **✅ Passed** · 9.2 s.

**Steps**

1. Right-click in the terminal
2. Use every entry
3. Test right-click paste and Shift+right-click

**Checked results**

- ✅ Terminal menu > Select all
- ✅ Terminal menu > Copy
- ✅ Terminal menu > Paste
- ✅ Terminal menu > Find
- ✅ Terminal menu > Replace in copy
- ✅ Terminal menu > Change Settings
- ✅ Terminal menu > Send ⌘C
- ✅ Terminal menu > Explain selection with AI
- ✅ Terminal menu > Clear scrollback
- ✅ this session's 'right button pastes' setting
- ✅ Shift + right-click opens the menu instead

![TC-102: Terminal menu: every entry, right-click paste](images/tc-102.webp)

## TC-103 Tab colours: every tab its own colour (tab, terminal frame, status bar) + Alt+number

Apple silicon: **✅ Passed** · 2.9 s. Intel: **✅ Passed** · 2.6 s.

**Steps**

1. Open several tabs
2. Compare tab, frame and status bar
3. Press Alt+number

**Checked results**

- ✅ 5 open tabs, every one with its own colour
- ✅ the tab bar shows each tab's colour
- ✅ the active terminal is framed in its tab colour
- ✅ status bar shows the active tab's colour chip
- ✅ ⌘2 switches to the second tab

![TC-103: Tab colours: every tab its own colour (tab, terminal frame, status bar) + Alt+number](images/tc-103.webp)

## TC-104 Tab colours: colour picker, Auto, and 'one colour per site folder' mode

Apple silicon: **✅ Passed** · 1.4 s. Intel: **✅ Passed** · 2.1 s.

**Steps**

1. Choose a colour, Auto, and one colour per folder

**Checked results**

- ✅ picked colour applied to the tab
- ✅ 'Auto' picks a colour no other open tab uses
- ✅ 'one colour per site folder' mode: same folder -> same colour

![TC-104: Tab colours: colour picker, Auto, and 'one colour per site folder' mode](images/tc-104.webp)

## TC-105 Views: grid, split vertical, split horizontal

Apple silicon: **✅ Passed** · 2.3 s. Intel: **✅ Passed** · 2.6 s.

**Steps**

1. Open several tabs
2. Choose grid, split vertical and split horizontal

**Checked results**

- ✅ grid view
- ✅ split-v view
- ✅ split-v switches in place
- ✅ split-h view
- ✅ split-h switches in place
- ✅ one current terminal

![TC-105: Views: grid, split vertical, split horizontal](images/tc-105.webp)

## TC-106 Switch terminal with ⇧⌘Space

Apple silicon: **✅ Passed** · 0.9 s. Intel: **✅ Passed** · 1.1 s.

**Steps**

1. Press ⇧⌘Space
2. Type part of a name

**Checked results**

- ✅ ⇧⌘Space opens the switcher and filters by name
- ✅ choosing it makes BRAVO the current terminal

![TC-106: Switch terminal with ⇧⌘Space](images/tc-106.webp)

## TC-107 Terminal typography, page view and local spelling

Apple silicon: **✅ Passed** · 2.4 s. Intel: **✅ Passed** · 3.9 s.

**Steps**

1. Change font and spacing
2. Open the page view
3. Type a misspelt word

**Checked results**

- ✅ Spelling leaves flags intact
- ✅ Zoom and emphasis
- ✅ Formatting retains earlier output and updates the terminal
- ✅ Read-only page
- ✅ Page typography follows through to live output
- ✅ Session font restored

![TC-107: Terminal typography, page view and local spelling](images/tc-107.webp)

## TC-108 Format bar: − / + / size box / Ctrl± / ⌘wheel / Reset

Apple silicon: **✅ Passed** · 3.1 s. Intel: **✅ Passed** · 5.5 s.

**Steps**

1. Use −, +, the size box, Ctrl with + and −, ⌘wheel and Reset

**Checked results**

- ✅ + twice: 14 -> 16 px on the active tab
- ✅ zoom applies to every open tab (All tabs)
- ✅ size field shows the new size
- ✅ − shrinks by 1 px
- ✅ typing 20 in the size box sets 20 px
- ✅ ⌘zooms in from the keyboard
- ✅ ⌘− zooms out from the keyboard
- ✅ ⌘mouse wheel zooms
- ✅ zoomed terminal still ends above the command bar
- ✅ Reset restores the session size

![TC-108: Format bar: − / + / size box / Ctrl± / ⌘wheel / Reset](images/tc-108.webp)

## TC-109 Format bar: bold, italic, underline, strike, fonts, spacing, colours, Save default

Apple silicon: **✅ Passed** · 7.2 s. Intel: **✅ Passed** · 9.0 s.

**Steps**

1. Use bold, italic, underline, strike, fonts, spacing and colours
2. Choose Save default

**Checked results**

- ✅ B makes the terminal text bold
- ✅ B button shows pressed
- ✅ I renders the text in italics
- ✅ U and S add underline and strikethrough
- ✅ font choice applies to the other tab too
- ✅ sans-serif fonts are offered for the terminal
- ✅ Format ▾ opens spacing and colour options
- ✅ line spacing 1.5×
- ✅ tracking +2 px
- ✅ colour scheme changes the terminal colours
- ✅ custom background colour applied
- ✅ Save default stores the formatting for future launches
- ✅ after reloading the window the saved formatting is back
- ✅ Reset clears emphasis on all tabs

![TC-109: Format bar: bold, italic, underline, strike, fonts, spacing, colours, Save default](images/tc-109.webp)

## TC-110 Page view: snapshot with reading fonts and formatting

Apple silicon: **✅ Passed** · 2.4 s. Intel: **✅ Passed** · 4.0 s.

**Steps**

1. Open the page view
2. Change its font
3. Look at the formatted copy

**Checked results**

- ✅ Page view shows the terminal's real output
- ✅ Page view uses a reading font (Georgia, Word-style)
- ✅ Page view bold
- ✅ Page view zoom follows the terminal
- ✅ closing Page view returns to the live terminal
- ✅ Page view never wrote anything to the shell

![TC-110: Page view: snapshot with reading fonts and formatting](images/tc-110.webp)

## TC-111 Mac search shortcuts in a terminal and scratch copy

Apple silicon: **✅ Passed** · 0.7 s. Intel: **✅ Passed** · 0.8 s.

**Steps**

1. Press ⌘F, F3, ⌥⌘F and ⌘G in a terminal

**Checked results**

- ✅ Find all reveals a hidden toolbar
- ✅ F3 selects text in the terminal
- ✅ Replace all edits only the copy
- ✅ Undo restores the copy
- ✅ Esc closes the find bar, then the dialog

![TC-111: Mac search shortcuts in a terminal and scratch copy](images/tc-111.webp)

## TC-112 Find in scrollback (⇧⌘F)

Apple silicon: **✅ Passed** · 0.6 s. Intel: **✅ Passed** · 0.6 s.

**Steps**

1. Press ⇧⌘F
2. Search a word from earlier output

**Checked results**

- ✅ find box opened

![TC-112: Find in scrollback (⇧⌘F)](images/tc-112.webp)

## TC-113 Find and Replace in editable text

Apple silicon: **✅ Passed** · 1.2 s. Intel: **✅ Passed** · 1.6 s.

**Steps**

1. Open an editor
2. Find and replace words

**Checked results**

- ✅ ⌥⌘F Replace all changes every match in the editor
- ✅ the terminal's own output was not changed

![TC-113: Find and Replace in editable text](images/tc-113.webp)

## TC-114 Find in all tabs -> Search results panel (Notepad++ style)

Apple silicon: **✅ Passed** · 1.9 s. Intel: **✅ Passed** · 2.2 s.

**Steps**

1. Press ⇧⌘H
2. Type a word
3. Click a hit

**Checked results**

- ✅ ⇧⌘H focuses Find in all tabs
- ✅ Find all searches every tab (results grouped by tab)
- ✅ Search results panel opens docked at the bottom
- ✅ clicking a result jumps to the tab and selects the match
- ✅ F4 moves to the next result
- ✅ previous searches kept (collapsible history)

![TC-114: Find in all tabs -> Search results panel (Notepad++ style)](images/tc-114.webp)

## TC-115 Mark all + bookmarks (⌘F2 / F2)

Apple silicon: **✅ Passed** · 1.2 s. Intel: **✅ Passed** · 1.3 s.

**Steps**

1. Mark all matches
2. Set bookmarks with ⌘F2
3. Jump with F2

**Checked results**

- ✅ Mark all highlights matches
- ✅ bookmark added on a line
- ✅ next-bookmark scrolls to it
- ✅ bookmarks listed in the results panel
- ✅ Clear marks

![TC-115: Mark all + bookmarks (⌘F2 / F2)](images/tc-115.webp)

## TC-116 Filter lines (grep the output, invert, context)

Apple silicon: **✅ Passed** · 1.4 s. Intel: **✅ Passed** · 1.6 s.

**Steps**

1. Press ⇧⌘L
2. Filter, invert, add context lines

**Checked results**

- ✅ results use the full width of the dialog
- ✅ Filter lines keeps only matching lines
- ✅ invert (grep -v) works
- ✅ context lines (±N)

![TC-116: Filter lines (grep the output, invert, context)](images/tc-116.webp)

## TC-117 Compare two tabs side by side

Apple silicon: **✅ Passed** · 0.8 s. Intel: **✅ Passed** · 1.0 s.

**Steps**

1. Press ⇧⌘K
2. Choose two tabs

**Checked results**

- ✅ compare two tabs shows added/removed lines
- ✅ side-by-side diff rows coloured
- ✅ unified diff available

![TC-117: Compare two tabs side by side](images/tc-117.webp)

## TC-118 Regex tester + save / copy output

Apple silicon: **✅ Passed** · 1.3 s. Intel: **✅ Passed** · 1.7 s.

**Steps**

1. Open the regex tester
2. Type a pattern
3. Save and copy the output

**Checked results**

- ✅ regex tester highlights matches + groups
- ✅ grep command generated
- ✅ Save output downloads the tab text
- ✅ Copy output to clipboard
- ✅ ⋯ menu lists more tools

![TC-118: Regex tester + save / copy output](images/tc-118.webp)

## TC-119 Session logging + log viewer

Apple silicon: **✅ Passed** · 0.4 s. Intel: **✅ Passed** · 0.4 s.

**Steps**

1. Connect a session with logging
2. Open the log

**Checked results**

- ✅ session log file is being written
- ✅ log has timestamped lines with real output
- ✅ log viewer lists it

![TC-119: Session logging + log viewer](images/tc-119.webp)

## TC-120 Session logs: open, analyze, folder

Apple silicon: **✅ Passed** · 1.6 s. Intel: **✅ Passed** · 1.8 s.

**Steps**

1. Choose File > Session logs
2. Open one
3. Choose Analyze
4. Open the folder

**Checked results**

- ✅ a session log opens
- ✅ Analyze sends its name to the AI
- ✅ Open folder

![TC-120: Session logs: open, analyze, folder](images/tc-120.webp)

## TC-121 Screenshot of the current terminal

Apple silicon: **✅ Passed** · 4.9 s. Intel: **✅ Passed** · 12.5 s.

**Steps**

1. Press ⇧⌘J
2. Save the picture
3. Read the saved file with OCR

**Checked results**

- ✅ ⇧⌘J takes the current terminal and opens the gallery
- ✅ the picture has the terminal's text, name and address
- ✅ only the visible part: line 5 scrolled away

![TC-121: Screenshot of the current terminal](images/tc-121.webp)

## TC-122 Hide addresses, black out a part

Apple silicon: **✅ Passed** · 3.7 s. Intel: **✅ Passed** · 5.2 s.

**Steps**

1. Tick Hide addresses
2. Black out a part
3. Save
4. Read the file with OCR

**Checked results**

- ✅ IP address and user@host are gone, the rest stays
- ✅ blacked-out part is really black in the file

![TC-122: Hide addresses, black out a part](images/tc-122.webp)

## TC-123 Screenshots of all tabs: PNG, PDF, attach

Apple silicon: **✅ Passed** · 6.2 s. Intel: **✅ Passed** · 16.0 s.

**Steps**

1. Take all tabs
2. Save as PNG and PDF
3. Attach to the chat

**Checked results**

- ✅ camera menu: this terminal, earlier output, all tabs, window
- ✅ one picture per tab, without switching tabs
- ✅ both are saved
- ✅ the background tab's own text is in its picture
- ✅ terminal colours are kept (red background)
- ✅ one PDF with a page per tab
- ✅ Attach to Brain puts them in the message box, not sent

![TC-123: Screenshots of all tabs: PNG, PDF, attach](images/tc-123.webp)

## TC-124 Terminal with earlier output, copy

Apple silicon: **✅ Passed** · 0.5 s. Intel: **✅ Passed** · 4.5 s.

**Steps**

1. Take the terminal with its earlier output
2. Copy it

**Checked results**

- ✅ earlier output is in the picture (80 lines and more)
- ✅ Copy puts a picture on the clipboard

![TC-124: Terminal with earlier output, copy](images/tc-124.webp)

## TC-125 Terminal output: one file, separate files

Apple silicon: **✅ Passed** · 0.6 s. Intel: **✅ Passed** · 1.1 s.

**Steps**

1. Choose File > Export output
2. Save one file, then one file per terminal

**Checked results**

- ✅ every open terminal is listed and chosen
- ✅ all terminals in one .log, each with a heading
- ✅ earlier output is included (line 1 of 80)
- ✅ separate files ask for a folder
- ✅ one file per terminal, each with its own output
- ✅ addresses hidden

![TC-125: Terminal output: one file, separate files](images/tc-125.webp)

## TC-126 Add to a log file, choose a file, copy

Apple silicon: **✅ Passed** · 1.0 s. Intel: **✅ Passed** · 3.0 s.

**Steps**

1. Add output to a log file
2. Choose another file
3. Copy to the clipboard

**Checked results**

- ✅ added to the end of a log file, only the current terminal, only the last lines
- ✅ the last log file is offered again
- ✅ the chat follows as plain text
- ✅ a file of my choice, replaced after a question, format from its name
- ✅ whole chat on the clipboard
- ✅ output of all terminals on the clipboard

![TC-126: Add to a log file, choose a file, copy](images/tc-126.webp)

## TC-127 Filter, compare, text and colour windows: every button

Apple silicon: **✅ Passed** · 7.5 s. Intel: **✅ Passed** · 7.4 s.

**Steps**

1. Press every button of the filter, compare, text and colour windows

**Checked results**

- ✅ Filter lines: remove duplicates
- ✅ Filter lines: Copy
- ✅ Filter lines: Save
- ✅ Filter lines: Show as search results
- ✅ Filter lines: Open in Text workbench
- ✅ Text workbench: Copy output
- ✅ Text workbench: from the clipboard
- ✅ Text workbench: from the selection
- ✅ Text workbench: Send to terminal asks first, then types
- ✅ Text workbench: Ask AI
- ✅ Compare: Copy diff
- ✅ Compare: Save
- ✅ Tab colour: own colour
- ✅ Tab colour: none
- ✅ Tab colour: automatic

![TC-127: Filter, compare, text and colour windows: every button](images/tc-127.webp)
