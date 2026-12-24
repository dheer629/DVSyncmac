/* Platform layer, loaded first. On a Mac: Command replaces Ctrl for app shortcuts (Ctrl stays with the shell),
   labels show Mac keys, and downloads / links work inside the native window (WKWebView has no tabs or downloads bar). */
"use strict";
const IS_MAC = /Mac/.test(navigator.platform);
const IS_MAC_APP = IS_MAC && !/Safari\/|Chrome\//.test(navigator.userAgent);       // the native window, not a browser
const modDown = e => IS_MAC ? e.metaKey : e.ctrlKey;
if (IS_MAC) document.documentElement.classList.add("mac");

const MAC_KEYS = [
  [/Send Ctrl\+C/g, "Send ⌃C"], [/Ctrl\+Shift\+Tab/g, "⌃⇧Tab"], [/Ctrl\+Tab/g, "⌃Tab"], [/Ctrl\+F1\b/g, "⌥⌘T"],
  [/Ctrl\+Shift\+([CV])\b/g, "⌘$1"], [/Ctrl\+H\b/g, "⌥⌘F"], [/Ctrl\+G\b/g, "⌘L"], [/Alt\+(\d)/g, "⌘$1"], [/Shift\+F3\b/g, "⇧F3"], [/(^|\s)F3\b/g, "$1⌘G"], [/(^|\s)F1\b/g, "$1⌘?"], [/\bAlt\+(?=[A-Z]\b)/g, "⌥"],
  [/Ctrl\+Shift\+/g, "⇧⌘"], [/Ctrl\+/g, "⌘"], [/Ctrl ([+−-])/g, "⌘$1"], [/Ctrl\/Shift/g, "⌘/⇧"], [/\bShift\+(?=F\d)/g, "⇧"],
  [/\bWindows Explorer\b|\bExplorer\b/g, "Finder"], [/\b[Tt]his PC\b/g, m => m[0] + "his Mac"], [/\banother PC\b/g, "another computer"], [/DPAPI encrypted/g, "encrypted, key in the macOS Keychain"],
];
const macText = s => IS_MAC && s ? MAC_KEYS.reduce((t, [rx, to]) => t.replace(rx, to), String(s)) : s;

// Labels written in the page itself. User content (code, output, editors) is never touched.
function macLabels(root) {
  if (!IS_MAC) return;
  for (const k of root.querySelectorAll("kbd")) {                 // <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>P</kbd>
    const s = { Ctrl: "⌘", Shift: "⇧", Alt: "⌥" }[k.textContent];
    if (s) { k.textContent = s; if (k.nextSibling?.data === "+") k.nextSibling.data = " "; }
  }
  const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
  while (w.nextNode()) {
    const n = w.currentNode;
    if (/Ctrl|Alt\+|Explorer|DPAPI|his PC|another PC/.test(n.data) && !n.parentElement.closest("pre,textarea,code,script,style,.out,.mono,.xterm,.msg,article,table")) {
      const t = macText(n.data);
      if (t !== n.data) n.data = t;
    }
  }
}
if (IS_MAC) {
  const fix = (el, a) => { const v = el.getAttribute(a), n = macText(v); if (v && n !== v) el.setAttribute(a, n); };
  document.addEventListener("mouseover", e => { const el = e.target.closest?.("[title]"); if (el) fix(el, "title"); }, true);
  document.addEventListener("DOMContentLoaded", () => { document.querySelectorAll("[placeholder]").forEach(el => fix(el, "placeholder")); macLabels(document.body); document.querySelectorAll("#menubar [title]").forEach(b => b.removeAttribute("title")); });      // no Alt+letter menus on a Mac
  document.addEventListener("focusin", e => { if (e.target.placeholder) fix(e.target, "placeholder"); });
}

if (IS_MAC) {
  // Safari's engine does not focus a clicked button. The page then loses the keyboard: Esc no longer closes the dialog it
  // was clicked in. Give the button the focus, as other browsers do, unless the page kept it elsewhere on purpose.
  document.addEventListener("mousedown", e => {
    const b = e.target.closest?.("button,summary,[tabindex]");
    if (!b || e.button || e.defaultPrevented) return;
    setTimeout(() => { if (b.isConnected && document.activeElement === document.body) b.focus({ preventScroll: true }); }, 0);
  });
  // Undo is shared by the whole page in this engine and can move the keyboard to a field behind the dialog.
  window.addEventListener("keydown", e => {
    if (e.key !== "Escape" || e.isComposing) return;
    const ov = [...document.querySelectorAll("#modal-root .overlay")].at(-1);
    if (!ov || ov.contains(document.activeElement) || !document.querySelector("#ctxmenu.hidden")) return;
    e.preventDefault(); e.stopImmediatePropagation();
    ov.querySelector("[data-close]")?.click();
  }, true);
}

if (IS_MAC_APP) {
  const send = async (path, opts) => {
    const r = await fetch(path, { method: "POST", ...opts }), d = await r.json();
    if (d.error) throw new Error(d.error);
    return d;
  };
  const json = b => ({ headers: { "Content-Type": "application/json" }, body: JSON.stringify(b) });
  const saved = d => { if (d.saved) toast("Saved to " + d.shown, "ok", "reveal:" + d.saved); };
  const fail = e => toast(e.message, "error");
  window.open = url => {
    url = String(url || "");
    if (url.startsWith("reveal:")) send("/api/native/reveal", json({ path: url.slice(7) })).catch(fail);
    else {
      const u = new URL(url, location.href);
      if (u.origin === location.origin) {
        const view = ["inline", "raw"].some(k => u.searchParams.get(k) === "1");
        send("/api/native/fetch", json({ path: u.pathname + u.search, view })).then(saved, fail);
      } else send("/api/native/open_url", json({ url: u.href })).catch(fail);
    }
    return null;
  };
  // <a download> clicked by script: hand the bytes to the app, which saves them in ~/Downloads
  const click = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function () {
    if (!this.download || !this.href.startsWith("blob:")) return click.call(this);
    const name = this.download;
    fetch(this.href).then(r => r.blob()).then(b => send("/api/native/save?name=" + encodeURIComponent(name), { body: b })).then(saved, fail);
  };
  document.addEventListener("click", e => {
    const a = e.target.closest?.("a[target=_blank]");
    if (a) { e.preventDefault(); window.open(a.href); }
  }, true);
}
