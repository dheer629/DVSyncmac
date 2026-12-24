# Tools and documents

[Test report](README.md) · 12 test cases

## TC-191 Network tools: port scan with banners

Apple silicon: **✅ Passed** · 0.3 s. Intel: **✅ Passed** · 0.4 s.

**Steps**

1. Scan a range of ports

**Checked results**

- ✅ port scan finds real sshd on 2222 and 2223
- ✅ service banner captured

![TC-191: Network tools: port scan with banners](images/tc-191.webp)

## TC-192 Network tools: all six, and no command injection

Apple silicon: **✅ Passed** · 6.6 s. Intel: **✅ Passed** · 7.5 s.

**Steps**

1. Use every network tool
2. Type a command after a host name

**Checked results**

- ✅ TCP port check: open port
- ✅ TCP port check: closed port
- ✅ port scan with a range
- ✅ DNS lookup
- ✅ find a free port
- ✅ which program uses a port: runs in a terminal you can see
- ✅ ping: runs in a terminal you can see
- ✅ a command hidden in the host name is refused with a clear message

![TC-192: Network tools: all six, and no command injection](images/tc-192.webp)

## TC-193 JWT decoder

Apple silicon: **✅ Passed** · 0.2 s. Intel: **✅ Passed** · 0.3 s.

**Steps**

1. Paste a token
2. Choose Decode

**Checked results**

- ✅ subject, roles and validity decoded offline

![TC-193: JWT decoder](images/tc-193.webp)

## TC-194 Text workbench (Notepad++ TextFX-style tools)

Apple silicon: **✅ Passed** · 2.1 s. Intel: **✅ Passed** · 2.9 s.

**Steps**

1. Load terminal text
2. Use sort, unique, JSON and extract tools

**Checked results**

- ✅ extract pod names
- ✅ extract IPs
- ✅ epoch -> date
- ✅ error/warning lines
- ✅ JSON pretty
- ✅ JSON -> YAML
- ✅ Base64 round-trip (chained)
- ✅ regex replace with groups
- ✅ SHA-256

![TC-194: Text workbench (Notepad++ TextFX-style tools)](images/tc-194.webp)

## TC-195 Text workbench: every tool with a known result

Apple silicon: **✅ Passed** · 4.1 s. Intel: **✅ Passed** · 5.3 s.

**Steps**

1. Use each of the 36 text tools with a known input
2. Use Column and Replace all
3. Type a wrong pattern

**Checked results**

- ✅ the test has a case for every tool of the workbench
- ✅ 36 text tools give the right result
- ✅ column
- ✅ find and replace with groups
- ✅ a wrong pattern is explained, not lost

![TC-195: Text workbench: every tool with a known result](images/tc-195.webp)

## TC-196 Text workbench: open Notepad++ files (encoding + EOL detection), save as UTF-8-BOM / CRLF

Apple silicon: **✅ Passed** · 4.8 s. Intel: **✅ Passed** · 5.1 s.

**Steps**

1. Open Notepad++ files
2. Save as UTF-8-BOM with CR LF

**Checked results**

- ✅ open npp_utf8.txt: status 'UTF-8 · Unix (LF) · 4 lines'
- ✅ open npp_utf8_bom.txt: status 'UTF-8-BOM · Unix (LF) · 4 lines'
- ✅ open npp_ansi_cp1252.txt: status 'ANSI (Windows-1252) · Unix (LF) · 4 lines'
- ✅ ANSI text decoded (€ — ’ “ ”)
- ✅ open npp_ucs2_le_bom.txt: status 'UTF-16 LE BOM · Unix (LF) · 4 lines'
- ✅ open npp_ucs2_be_bom.txt: status 'UTF-16 BE BOM · Unix (LF) · 4 lines'
- ✅ open npp_utf16le_nobom.txt: status 'UTF-16 LE · Unix (LF) · 4 lines'
- ✅ open eol_windows_crlf.txt: status 'UTF-8 · Mixed EOL: Windows (CR LF) + Unix (LF) · 4 lines'
- ✅ open eol_unix_lf.txt: status 'UTF-8 · Unix (LF) · 4 lines'
- ✅ open eol_old_mac_cr.txt: status 'UTF-8 · Macintosh (CR) · 4 lines'
- ✅ open eol_mixed.txt: status 'UTF-8 · Mixed EOL: Windows (CR LF) + Unix (LF) + Macintosh (CR) · 4 lines'
- ✅ binary file refused with a message
- ✅ Save as UTF-8-BOM + Windows CR LF: BOM present, only CRLF line ends
- ✅ saved file keeps the original name

![TC-196: Text workbench: open Notepad++ files (encoding + EOL detection), save as UTF-8-BOM / CRLF](images/tc-196.webp)

## TC-197 MOP generator (txt / pdf / html / md) + Documents panel

Apple silicon: **✅ Passed** · 0.4 s. Intel: **✅ Passed** · 0.6 s.

**Steps**

1. Choose New MOP
2. Fill it in
3. Create txt, pdf, html and md
4. Open the documents panel

**Checked results**

- ✅ Notepad++ txt (CRLF) with literal commands
- ✅ native PDF valid
- ✅ html + md also written
- ✅ the MOP is also filed in the local RAG folder (kb/MOP)

![TC-197: MOP generator (txt / pdf / html / md) + Documents panel](images/tc-197.webp)

## TC-198 Documents: new MOP and cheat sheet, open, folder, delete

Apple silicon: **✅ Passed** · 6.7 s. Intel: **✅ Passed** · 6.7 s.

**Steps**

1. Create a MOP and a cheat sheet with an IPv6 address in a command
2. Open, delete, open the folder

**Checked results**

- ✅ a command that contains '::' stays complete in the MOP
- ✅ … and in a cheat sheet
- ✅ a document can be deleted (all formats)
- ✅ a document opens
- ✅ Open folder

![TC-198: Documents: new MOP and cheat sheet, open, folder, delete](images/tc-198.webp)

## TC-199 MOP .txt export opens cleanly in Notepad++ (UTF-8-BOM, CR LF)

Apple silicon: **✅ Passed** · 1.6 s. Intel: **✅ Passed** · 2.7 s.

**Steps**

1. Export a MOP as text
2. Check encoding and line ends

**Checked results**

- ✅ MOP .txt starts with UTF-8 BOM (Notepad++ shows UTF-8-BOM)
- ✅ MOP .txt uses Windows CR LF only
- ✅ typographic dash/quotes folded to ASCII (copy-paste safe into a shell), command literal
- ✅ same bytes from the MOP generator

![TC-199: MOP .txt export opens cleanly in Notepad++ (UTF-8-BOM, CR LF)](images/tc-199.webp)

## TC-200 Brand on MOP exports (txt / html / sh)

Apple silicon: **✅ Passed** · 0.0 s. Intel: **✅ Passed** · 0.0 s.

**Steps**

1. Create a MOP as txt, html and sh
2. Read header and footer

**Checked results**

- ✅ MOP .txt footer: Generated by DVSynq AI (no personal name in documents)
- ✅ MOP .html and .sh carry the product brand only
- ✅ MOP author defaults to DVSynq Agents

![TC-200: Brand on MOP exports (txt / html / sh)](images/tc-200.webp)

## TC-201 DVSynq Insight: root-cause workflows -> Brain

Apple silicon: **✅ Passed** · 0.9 s. Intel: **✅ Passed** · 1.7 s.

**Steps**

1. Open Insight
2. Choose a workflow

**Checked results**

- ✅ Insight offers 6 root-cause workflows
- ✅ Safe diagnosis masks evidence before approval
- ✅ Local review detects memory and restart signals without a model request
- ✅ Insight hands the question to DVSynq Brain

![TC-201: DVSynq Insight: root-cause workflows -> Brain](images/tc-201.webp)

## TC-202 Safe diagnosis: local review, masking, signals and report

Apple silicon: **✅ Passed** · 0.8 s. Intel: **✅ Passed** · 1.0 s.

**Steps**

1. Choose AI > Safe diagnosis
2. Review the masked evidence
3. Read the report

**Checked results**

- ✅ 'Use last 300 lines' loads the terminal output
- ✅ Review locally masks the IMSI before anything is shared
- ✅ local signals find the error and the crash loop
- ✅ nothing was sent to the AI before approval
- ✅ Save report writes a plain-text incident report

![TC-202: Safe diagnosis: local review, masking, signals and report](images/tc-202.webp)
