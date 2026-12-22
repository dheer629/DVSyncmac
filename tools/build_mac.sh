#!/bin/bash
# Build DVSynq.app and a DMG for this Mac's CPU.   bash tools/build_mac.sh
# Without a certificate the app is ad-hoc signed. For a Developer ID build set CODESIGN_IDENTITY, and to notarise also
# NOTARY_APPLE_ID, NOTARY_TEAM_ID and NOTARY_PASSWORD (an app-specific password).
set -euo pipefail
cd "$(dirname "$0")/.."
[ "$(uname -s)" = Darwin ] || { echo "Run this on a Mac"; exit 1; }
PY="${PYTHON:-python3}"
"$PY" -c 'import sys; assert (3,10) <= sys.version_info[:2] <= (3,12), "Python 3.10 - 3.12 is needed (local OCR has no newer wheels)"'
VER=$("$PY" -c 'import dvsynq; print(dvsynq.__version__)')
ARCH=$(uname -m); [ "$ARCH" = arm64 ] && NAME=AppleSilicon || NAME=Intel
rm -rf build dist
export MACOS_MIN="${MACOS_MIN:-14.0}"
"$PY" -m PyInstaller --noconfirm DVSynq-mac.spec
rm -rf dist/DVSynq
# Every bundled library must run on the oldest macOS the app claims to support.
find dist/DVSynq.app -type f \( -name '*.so' -o -name '*.dylib' -o -perm +111 \) -print0 | xargs -0 -n 40 otool -l 2>/dev/null |
  awk -v max="$MACOS_MIN" '/:$/{f=$0} $1=="minos"||($1=="version"&&v){split($2,a,".");split(max,m,"."); if(a[1]+0>m[1]+0||(a[1]+0==m[1]+0&&a[2]+0>m[2]+0)){print "needs macOS " $2 ": " f; bad=1}} {v=($2=="LC_VERSION_MIN_MACOSX")||(v&&$1!="version")} END{exit bad}'
echo "all libraries run on macOS $MACOS_MIN or newer"
if [ -n "${CODESIGN_IDENTITY:-}" ]; then
  codesign --force --deep --options runtime --timestamp --entitlements installer/mac/entitlements.plist --sign "$CODESIGN_IDENTITY" dist/DVSynq.app
else
  codesign --force --deep --sign - dist/DVSynq.app
fi
codesign --verify --deep --strict dist/DVSynq.app
DMG="dist/DVSynq-$VER-$NAME.dmg"
mkdir -p build/dmg && cp -R dist/DVSynq.app build/dmg/ && ln -s /Applications build/dmg/Applications
for i in 1 2 3; do hdiutil create -volname "DVSynq AI $VER" -srcfolder build/dmg -fs HFS+ -format UDZO -ov "$DMG" && break; sleep 5; done
if [ -n "${CODESIGN_IDENTITY:-}" ]; then
  codesign --timestamp --sign "$CODESIGN_IDENTITY" "$DMG"
  if [ -n "${NOTARY_PASSWORD:-}" ]; then
    xcrun notarytool submit "$DMG" --apple-id "$NOTARY_APPLE_ID" --team-id "$NOTARY_TEAM_ID" --password "$NOTARY_PASSWORD" --wait
    xcrun stapler staple "$DMG"
  fi
fi
hdiutil verify -quiet "$DMG"
(cd dist && shasum -a 256 "$(basename "$DMG")" > "$(basename "$DMG").sha256" && cat "$(basename "$DMG").sha256")
