#!/bin/bash
# usage: scripts/publish_media.sh out/x.mp4 <nom-sans-espace>  -> affiche l'URL publique
# Branche "media" : un seul commit, les 5 dernieres (jsDelivr : 20 Mo max par video, 150 Mo en tout) videos seulement.
set -e; cd "$(dirname "$0")/.."; T=$(mktemp -d); R=$(git remote get-url origin)
git init -q "$T"; git -C "$T" remote add origin "$R"
if git -C "$T" fetch -q --depth 1 origin media 2>/dev/null; then git -C "$T" checkout -q FETCH_HEAD -- .; fi
cp "$1" "$T/$2.mp4"; (cd "$T"; ls -1 *.mp4 | sort -r | tail -n +6 | xargs -r rm -f)
git -C "$T" checkout -q --orphan media; git -C "$T" add -A
git -C "$T" -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "Video $2"; git -C "$T" push -qf origin media
echo "https://cdn.jsdelivr.net/gh/LabSleep/night-show-videos@media/$2.mp4"
