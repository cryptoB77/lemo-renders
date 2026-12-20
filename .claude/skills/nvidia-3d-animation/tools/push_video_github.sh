#!/usr/bin/env bash
# push_video_github.sh: the reliable way to get a big MP4 (plus thumbnails, credits, voiceover) out of a cloud session: the
# app's file card is slow and cuts large files mid-way. Commits the files to videos/<slug>/ on a separate branch of the
# owner's repo and prints raw download links (resumable). GitHub limits: 100 MB per file (8 min 1080p is ~91 MB).
# Releases are blocked for this session type (HTTP 403), so a branch is used. A PUBLIC repo makes the files public until
# the branch is deleted: say so. The repo must be attached with push access (add_repo access=push) and cloned (shallow ok).
# Usage: bash push_video_github.sh <repo_clone_dir> <owner/repo> <branch> <slug> <file>...
#   DEST=videos/shorts/v2  put the files in that folder instead of videos/<slug> (never overwrites another folder's files)
#   TRAILER_FILE=<file>    text appended to the commit message: put the session's attribution lines in it
#                          (Co-Authored-By / Claude-Session from the system reminder). Without it the script stops.
# (2026-12-14: the trailer Shorts were pushed by hand because this script committed without the attribution lines.)
set -euo pipefail
R=$1 REPO=$2 BR=$3 SLUG=$4; shift 4
[ -n "${TRAILER_FILE:-}" ] && [ -s "$TRAILER_FILE" ] || { echo "Set TRAILER_FILE to a file with the session's commit attribution lines"; exit 1; }
TRAILER_FILE=$(readlink -f "$TRAILER_FILE"); DEST=${DEST:-videos/$SLUG}
for f in "$@"; do [ -f "$f" ] || { echo "missing: $f"; exit 1; }; done
FILES=(); for f in "$@"; do FILES+=("$(readlink -f "$f")"); done; set -- "${FILES[@]}"; cd "$R"
for f in "$@"; do s=$(stat -c %s "$f"); [ "$s" -lt 99000000 ] || { echo "TOO BIG for GitHub (100 MB): $f ($s bytes): re-encode at a lower bitrate or split"; exit 1; }; done
git checkout -q -B "$BR"; mkdir -p "$DEST"
for f in "$@"; do b=$(basename "$f"); if [ -e "$DEST/$b" ] && ! cmp -s "$f" "$DEST/$b"; then echo "REFUSED: $DEST/$b already exists with other content (use a new DEST)"; exit 1; fi; cp "$f" "$DEST/"; done
MSGF=$(mktemp); { printf 'Add %s files for download\n\n' "$SLUG"; cat "$TRAILER_FILE"; } > "$MSGF"
git add "$DEST" && git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit -q -F "$MSGF" || true; rm -f "$MSGF"
for i in 1 2 3 4; do git -c push.negotiate=true push -u origin "$BR" && break; sleep $((i*5)); done
git config --get-all remote.origin.fetch | grep -q "refs/heads/$BR:" || git config --add remote.origin.fetch "+refs/heads/$BR:refs/remotes/origin/$BR"
git fetch -q origin; git branch -u "origin/$BR" >/dev/null
echo "BASE=https://github.com/$REPO/raw/$BR/$DEST"
for f in "$@"; do b=$(basename "$f"); echo "https://github.com/$REPO/raw/$BR/$DEST/$b  ($(stat -c %s "$f") bytes)"; done
