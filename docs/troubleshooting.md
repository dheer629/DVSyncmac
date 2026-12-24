# Troubleshooting

## DVSynq does not start

| Symptom | What to do |
|---|---|
| macOS says it cannot check the app | Open **System Settings → Privacy & Security** and choose **Open Anyway** |
| Nothing appears | Run `/Applications/DVSynq.app/Contents/MacOS/DVSynq` in Terminal. It shows every message. The log is `~/Library/Application Support/DVSynq/logs/startup.log`. |
| "Native window unavailable" | Run `dvsynq --browser` to use a browser window |
| `dvsynq` is not found | Choose **File → Install the dvsynq command** |
| macOS asks about the Keychain | Choose **Always Allow**. DVSynq keeps the key for saved passwords there. |

## Connecting

| Symptom | What to do |
|---|---|
| Authentication failed | Check the user name first. For cloud servers, see [the user of each image](sessions.md#keys-and-cloud-servers). |
| "Server accepts only keys" | Set a key in **Change Settings → SSH → Auth** |
| The host key changed | Stop. Ask the owner of the server whether it was rebuilt. Then remove its line from `known_hosts`. |
| "No route to host" on your own network | Allow DVSynq in **System Settings → Privacy & Security → Local Network** |
| Timeout | Check VPN, firewall and address with **Tools → Network tools** |
| The proxy is not reachable | See [Sessions that depend on a gateway](tunnels.md#sessions-that-depend-on-a-gateway) |
| The connection drops when idle | Set a keepalive in **Change Settings → Connection** |
| A serial port is busy | Close the other program that uses it |

## Terminal

| Symptom | What to do |
|---|---|
| Strange characters | Set the encoding of the session. Older devices may need `latin-1`. |
| `kubectl` or `helm` is not found in a local tab | Set PATH in `~/.zprofile` and restart DVSynq |
| A panel disappeared | Open it from **View**, or press **⇧⌘0** |
| X11 programs show nothing | Install and start [XQuartz](https://www.xquartz.org), and turn on X11 in the session |

## Files, tunnels and clusters

| Symptom | What to do |
|---|---|
| SFTP is not available | Choose **Auto** or **SCP** in Transfer |
| Permission denied | Your account may not write there. Copy to a folder you own first. |
| A tunnel does not start | Choose **Diagnose** in the Tunnels panel. See [Repair a tunnel](tunnels.md#repair-a-tunnel). |
| Kubernetes says "Forbidden" | Your account lacks the permission. See [Missing permissions](kubernetes-and-monitoring.md#missing-permissions). |
| No CPU or memory values for pods | The cluster has no metrics service, or you may not read it |

## Brain

| Symptom | What to do |
|---|---|
| No API key, HTTP 401 to 404 | See [AI providers](ai-providers.md#if-it-does-not-work) |
| An approved command seems to hang | Look at the terminal. A prompt or running program may be waiting. |
| The queue does not continue | Choose **Resume**. It pauses after an error or Stop. |

## Report a problem

Open an [issue](https://github.com/dheer629/DVSyncmac/issues) with the version from **Help → About**, the steps, and what you saw. Remove host names, user names, addresses and keys first.
