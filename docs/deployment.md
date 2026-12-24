# Deployment

For administrators who qualify, sign and distribute DVSynq in an organisation.

## Before you start

- Release builds are **not code-signed**. Sign them yourself if your policy requires it.
- Release builds are not notarised by Apple either, so macOS asks the user to confirm the first start.
- DVSynq needs macOS 14 or later. It uses the web view that is part of macOS.
- Brain is optional. Decide which AI providers people may use, and see [Security and privacy](../SECURITY.md).

## What to check

| Area | Evidence |
|---|---|
| Build | Tests, package, installer and upgrade pass for the exact commit |
| Network | Sign-in and a request work through your proxy with your certificates |
| Load | 100 sessions at once, each receiving its own output |
| Endurance | A 24-hour run without growing memory or lost sessions |
| Distribution | Valid signatures and checksums, then a clean installation and an upgrade |

## Prepare a test Mac

Use a separate macOS account, Python 3.12 and a clean checkout.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m pytest -q -rs tests
```

Keep test data out of your own profile:

```bash
mkdir -p ~/DVSynq-validation
export DVSYNQ_HOME=~/DVSynq-validation/profile
python -m dvsynq
```

## Test AI providers

1. Save the proxy and CA file in **Settings → AI agent → Advanced**.
2. Sign in to the providers you allow and select a model for each. The check skips `auto`.
3. Check the configuration without sending anything:

   ```bash
   python -m tools.provider_probe --data-dir ~/DVSynq-validation/profile openai azure
   ```

4. Send one fixed test prompt to each. This can cost money.

   ```bash
   python -m tools.provider_probe --live --data-dir ~/DVSynq-validation/profile --output ~/DVSynq-validation/providers.json openai azure
   ```

A pass shows that the account can get a text answer. It does not test tools, images or limits.

## Test load and endurance

The test starts its own SSH server on the Mac. It does not connect to your hosts.

```bash
python -m tools.session_probe --sessions 100 --seconds 180 --interval 10 --output ~/DVSynq-validation/load.jsonl
python -m tools.session_probe --sessions 100 --seconds 86400 --interval 60 --output ~/DVSynq-validation/soak.jsonl
python -m tools.check_evidence ~/DVSynq-validation/providers.json ~/DVSynq-validation/soak.jsonl
```

`check_evidence` fails if samples are missing, the run was too short or the versions differ. It requires a live result for **all 16** providers, so it fails if you tested only some of them.

## Sign and notarise a build

You need a Mac with the Xcode command-line tools, an Apple Developer ID certificate in your keychain, and an app-specific password.

```bash
CODESIGN_IDENTITY="Developer ID Application: Example Ltd (TEAMID1234)" \
NOTARY_APPLE_ID="builds@example.com" NOTARY_TEAM_ID="TEAMID1234" NOTARY_PASSWORD="app-specific-password" \
PYTHON=.venv/bin/python bash tools/build_mac.sh
```

The script builds the app for this Mac's chip, signs and notarises it, and writes the DMG with its checksum to `dist/`. Build on an Apple silicon Mac and on an Intel Mac to serve both. Never commit a certificate or password to the repository.

Install the signed DMG on a clean Mac and as an upgrade before you distribute it, and keep the previous one for a rollback.
