# Several terminals at once

[Test report](README.md) · 10 test cases

## TC-128 Command bar broadcast to selected tabs

Apple silicon: **✅ Passed** · 1.6 s. Intel: **✅ Passed** · 1.6 s.

**Steps**

1. Tick two tabs
2. Type a command in the command bar

**Checked results**

- ✅ no implicit recipient
- ✅ recipient preview
- ✅ tab 1 received
- ✅ tab 2 received
- ✅ tab 3 (not selected) untouched

![TC-128: Command bar broadcast to selected tabs](images/tc-128.webp)

## TC-129 Command bar shows recipients and keeps the command when none is connected

Apple silicon: **✅ Passed** · 1.2 s. Intel: **✅ Passed** · 1.4 s.

**Steps**

1. Look at the recipients in the command bar
2. Send with no tab connected

**Checked results**

- ✅ command bar names its recipient before sending
- ✅ no checked tab -> 'No target'
- ✅ with no recipient the command stays in the bar
- ✅ and nothing was sent to any terminal

![TC-129: Command bar shows recipients and keeps the command when none is connected](images/tc-129.webp)

## TC-130 MultiExec (MobaXterm-style mirrored typing)

Apple silicon: **✅ Passed** · 2.0 s. Intel: **✅ Passed** · 2.0 s.

**Steps**

1. Tick two tabs
2. Switch on MultiExec
3. Type

**Checked results**

- ✅ keyboard broadcast warning
- ✅ typed once, ran in tab 1
- ✅ mirrored to tab 2
- ✅ unchecked terminal excluded
- ✅ leaving confirmed group stops mirroring

![TC-130: MultiExec (MobaXterm-style mirrored typing)](images/tc-130.webp)

## TC-131 MultiExec needs a checked, confirmed group and stops when it changes

Apple silicon: **✅ Passed** · 2.1 s. Intel: **✅ Passed** · 2.4 s.

**Steps**

1. Try MultiExec without ticked tabs
2. Confirm a group
3. Change the group

**Checked results**

- ✅ MultiExec will not start without a checked group
- ✅ with both tabs checked and confirmed, MultiExec turns on
- ✅ the stop button lists both recipients
- ✅ typing is mirrored to both real terminals
- ✅ changing the group turns MultiExec off

![TC-131: MultiExec needs a checked, confirmed group and stops when it changes](images/tc-131.webp)

## TC-132 Multi-tab mode - Type: one command typed into 3 selected terminals (grid view, colour-framed)

Apple silicon: **✅ Passed** · 1.6 s. Intel: **✅ Passed** · 2.4 s.

**Steps**

1. Press ⇧⌘B
2. Tick three terminals
3. Type one command

**Checked results**

- ✅ Multi-tab bar opens with a chip per tab
- ✅ 3 tabs selected via chips
- ✅ typed into all 3 selected terminals
- ✅ ... and not into the unselected DUBLIN-site tab
- ✅ the alpha site tab ran it as its own user
- ✅ recorded in the command history (source multitab)

![TC-132: Multi-tab mode - Type: one command typed into 3 selected terminals (grid view, colour-framed)](images/tc-132.webp)

## TC-133 Multi-tab mode - Collect: one command on 3 site tabs, results side by side, differences highlighted

Apple silicon: **✅ Passed** · 1.2 s. Intel: **✅ Passed** · 2.2 s.

**Steps**

1. Choose Collect
2. Run one command on three sites
3. Compare the results

**Checked results**

- ✅ 3 result cards, one per selected tab
- ✅ each card shows that host's real file (DELTA: standby, order_sync=stopped)
- ✅ differences against the first tab are highlighted
- ✅ 'outputs differ' summary
- ✅ the command is visible in each terminal, not hidden
- ✅ 'differences only' hides identical lines

![TC-133: Multi-tab mode - Collect: one command on 3 site tabs, results side by side, differences highlighted](images/tc-133.webp)

## TC-134 Multi-tab mode: dangerous commands ask first; select by site folder, All, Invert

Apple silicon: **✅ Passed** · 1.3 s. Intel: **✅ Passed** · 1.9 s.

**Steps**

1. Collect a dangerous command
2. Select by folder, All, Invert

**Checked results**

- ✅ dangerous multi-tab command needs confirmation, with impact
- ✅ Cancel: nothing ran on any tab
- ✅ site folder 'SITES' selects every open tab of that folder
- ✅ Invert selects the other connected tabs

![TC-134: Multi-tab mode: dangerous commands ask first; select by site folder, All, Invert](images/tc-134.webp)

## TC-135 Multi-tab with DVSynq Brain: '#' on selected tabs, Brain selects tabs and runs side by side

Apple silicon: **✅ Passed** · 1.1 s. Intel: **✅ Passed** · 2.1 s.

**Steps**

1. Type # and a wish with several tabs ticked

**Checked results**

- ✅ '#' in multi-tab mode: Brain ran on exactly the selected tabs and compared them
- ✅ Brain's run appears in the Multi-run panel
- ✅ ticking tabs other than the current one is asked first
- ✅ Brain ticked the site tabs and switched the bar to Collect (select_tabs)
- ✅ Brain's comparison shows both roles

![TC-135: Multi-tab with DVSynq Brain: '#' on selected tabs, Brain selects tabs and runs side by side](images/tc-135.webp)

## TC-136 Multi-tab mode keyboard toggle (⇧⌘B)

Apple silicon: **✅ Passed** · 0.7 s. Intel: **✅ Passed** · 0.8 s.

**Steps**

1. Press ⇧⌘B twice

**Checked results**

- ✅ ⇧⌘B toggles Multi-tab mode off
- ✅ ... and on again

![TC-136: Multi-tab mode keyboard toggle (⇧⌘B)](images/tc-136.webp)

## TC-137 Collect, Pulse and history: every button

Apple silicon: **✅ Passed** · 5.7 s. Intel: **✅ Passed** · 5.8 s.

**Steps**

1. Collect one command from two tabs
2. Press every button of the results, of Pulse and of the history

**Checked results**

- ✅ one command on two tabs, collected
- ✅ Copy the results
- ✅ Save the results
- ✅ a double-click on a result opens its tab
- ✅ Compare with Brain sends the results
- ✅ Pulse probes both hosts after a question
- ✅ a click on a host opens its tab
- ✅ Insight asks Brain about the hosts
- ✅ the command is in the history
- ✅ clear empties the history

![TC-137: Collect, Pulse and history: every button](images/tc-137.webp)
