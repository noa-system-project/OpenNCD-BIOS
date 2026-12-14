#!/bin/sh
# Release notes for an OpenNCD BIOS NoaCustom release, written to stdout.
#   release_notes.sh <version> <openncd.bin> <link base>
#   version:   e.g. "NoaCustom v1" (the CHANGELOG section to copy)
#   link base: where relative links in the README sections point, e.g.
#              https://github.com/noa-system-project/OpenNCD-BIOS/blob/noacustom-v1
# The notes start with what NoaCustom is and how it differs from upstream
# (the same sections as the README, English then Japanese), then the licence
# line for the NOA artwork, the hashes and the changelog section. How to use
# the BIOS in NOA System is documented on the NOA side, not here.
set -eu
version=$1 bin=$2 base=$3

# README lines from the heading $2 up to (not including) the heading $3.
section() {
    awk -v from="$2" -v to="$3" '
        index($0, from) == 1 { on = 1 }
        on && index($0, to) == 1 { exit }
        on { print }' "$1" |
    sed -E "s#\]\(([^):]+)\)#](${base}/\1)#g"
}

en=$(section README.md "## What is this?" "## Getting it")
ja=$(section README_ja.md "## これは何？" "## 入手")
log=$(awk -v h="## $version " 'index($0, h) == 1 { seen = 1; next } seen && /^## / { exit } seen' CHANGELOG.md)
[ -n "$en" ] && [ -n "$ja" ] && [ -n "$log" ] || { echo "release_notes.sh: a section is missing" >&2; exit 1; }

sha1=$(sha1sum "$bin" | cut -d' ' -f1)
sha256=$(sha256sum "$bin" | cut -d' ' -f1)

printf '%s\n\n%s\n\n' "$en" "$ja"
echo "---"
echo ""
echo "The NOA System logo on the loading screen is not under the zlib License; see \`NOA_ARTWORK.md\` in the zip. / ロード画面の NOA System のロゴは zlib License の対象外です。zip の中の \`NOA_ARTWORK.md\` を見てください。"
echo ""
echo "- \`openncd.bin\` SHA-1: \`$sha1\`"
echo "- \`openncd.bin\` SHA-256: \`$sha256\`"
echo ""
echo "## Changelog: $version"
printf '%s\n' "$log"
