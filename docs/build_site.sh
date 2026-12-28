#!/usr/bin/env bash
# Build one site with the docs of the checkout ("latest") and of each release tag.
# Usage: docs/build_site.sh [output directory]
set -euo pipefail

cd "$(dirname "$0")/.."
out="${1:-docs/_build/site}"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

version_of() {
    sed -n "s/^VERSION = '\(.*\)'/\1/p"
}

# Tags before v0.4.4 do not match VERSION. Skip them.
tags="$(git tag --list 'v*' --contains v0.4.4 --sort=-v:refname | xargs)"
export DOCS_VERSIONS="latest $tags"

# All versions use the current conf.py, so old versions also list new releases.
build() { # name, source directory, version
    DOCS_CURRENT="$1" python -m sphinx -q -b html -c docs \
        -D version="$3" -D release="$3" -d "$tmp/doctrees-$1" "$2" "$out/$1"
}

rm -rf "$out"
build latest docs "$(version_of < suit/__init__.py)"
for tag in $tags; do
    mkdir "$tmp/$tag"
    git archive "$tag" docs | tar -x -C "$tmp/$tag"
    build "$tag" "$tmp/$tag/docs" "${tag#v}"
done
echo '<!DOCTYPE html><meta http-equiv="refresh" content="0; url=latest/"><a href="latest/">Documentation</a>' > "$out/index.html"
echo "Built: $DOCS_VERSIONS"
