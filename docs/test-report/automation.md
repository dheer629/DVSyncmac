# Automation

[Test report](README.md) · 8 test cases

## TC-138 DVSynq Flow: snippets, macros, MultiExec and scripts in one panel

Apple silicon: **✅ Passed** · 2.5 s. Intel: **✅ Passed** · 3.3 s.

**Steps**

1. Open the Flow panel
2. Use a snippet, a macro, MultiExec and a script

**Checked results**

- ✅ inactive dock tabs' close buttons can't be hit by a click on the tab
- ✅ switching Flow/Tools tabs repeatedly never closes a panel
- ✅ Flow panel: snippets, macros, scripts & automation
- ✅ empty selection cannot broadcast
- ✅ MultiExec toggled from Flow
- ✅ Python scripts opened from Flow

![TC-138: DVSynq Flow: snippets, macros, MultiExec and scripts in one panel](images/tc-138.webp)

## TC-139 Button bar snippet

Apple silicon: **✅ Passed** · 0.4 s. Intel: **✅ Passed** · 0.5 s.

**Steps**

1. Pin a snippet
2. Click its button

**Checked results**

- ✅ button-bar snippet ran df -h

![TC-139: Button bar snippet](images/tc-139.webp)

## TC-140 Command builder snippet with {{placeholder}} choices

Apple silicon: **✅ Passed** · 0.6 s. Intel: **✅ Passed** · 0.9 s.

**Steps**

1. Run a snippet with placeholders
2. Choose the values

**Checked results**

- ✅ builder filled placeholder and ran it (real svc-b.log)

![TC-140: Command builder snippet with {{placeholder}} choices](images/tc-140.webp)

## TC-141 Snippet stops on focus change without retargeting

Apple silicon: **✅ Passed** · 0.7 s. Intel: **✅ Passed** · 0.8 s.

**Steps**

1. Start a multi-line snippet
2. Change the tab while it runs

**Checked results**

- ✅ first line reached original tab
- ✅ focus change cancelled remaining lines
- ✅ new focus received no lines

![TC-141: Snippet stops on focus change without retargeting](images/tc-141.webp)

## TC-142 Snippet menu: every entry; delete a macro

Apple silicon: **✅ Passed** · 4.5 s. Intel: **✅ Passed** · 4.9 s.

**Steps**

1. Create a snippet
2. Use every entry of its menu
3. Delete a macro

**Checked results**

- ✅ new snippet
- ✅ Snippet menu > Send to active
- ✅ Snippet menu > Send to all
- ✅ Snippet menu > Send to selected
- ✅ Snippet menu > Pin to button bar
- ✅ Snippet menu > Unpin
- ✅ Snippet menu > Edit
- ✅ Snippet menu > Ask AI
- ✅ Snippet menu > Delete
- ✅ a macro can be deleted

![TC-142: Snippet menu: every entry; delete a macro](images/tc-142.webp)

## TC-143 Macro record + replay

Apple silicon: **✅ Passed** · 4.0 s. Intel: **✅ Passed** · 4.4 s.

**Steps**

1. Record keys
2. Play them in another tab

**Checked results**

- ✅ macro recorded
- ✅ macro replayed

![TC-143: Macro record + replay](images/tc-143.webp)

## TC-144 SecureCRT-style Python script (dt API)

Apple silicon: **✅ Passed** · 1.0 s. Intel: **✅ Passed** · 1.1 s.

**Steps**

1. Write a Python script with dt.open, dt.run and dt.log
2. Run it

**Checked results**

- ✅ Python script opened a session and ran a real command

![TC-144: SecureCRT-style Python script (dt API)](images/tc-144.webp)

## TC-145 Scripts window: new, save, run, open, delete, write with AI

Apple silicon: **✅ Passed** · 1.7 s. Intel: **✅ Passed** · 2.0 s.

**Steps**

1. Create a script
2. Save, run, open and delete it
3. Let Brain write one

**Checked results**

- ✅ New gives an empty script
- ✅ Save and Run shows the output
- ✅ Save keeps the change
- ✅ a click in the list opens it
- ✅ Delete removes it
- ✅ AI: write script asks Brain, and says not to run it

![TC-145: Scripts window: new, save, run, open, delete, write with AI](images/tc-145.webp)
