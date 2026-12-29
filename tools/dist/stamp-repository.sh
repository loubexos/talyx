#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later

set -euo pipefail

die() {
    echo "stamp-repository: $*" >&2
    exit 1
}

[ "$#" -eq 1 ] || die "usage: stamp-repository.sh OWNER/REPO"
repo="$1"
[[ "$repo" =~ ^[0-9A-Za-z-]+/[0-9A-Za-z._-]+$ ]] || die "$repo is not a GitHub repository"
[ "$repo" != fluxerapp/fluxer ] || exit 0
owner="${repo%%/*}"
owner="${owner,,}"

cd "$(dirname "$0")/../.."
files=(
    fluxer_native/internal/updates/command.go
    fluxer_rexctl/internal/instance/classify.go
    fluxer_rexctl/internal/release/release.go
    fluxer_rexctl/internal/settings/keys.go
    fluxer_rexctl/internal/settings/repository.go
    fluxer_rexctl/internal/settings/catalog.json
    deploy/helm/fluxer/values.yaml
    deploy/helm/fluxer/templates/_helpers.tpl
    packaging/monolith/Dockerfile
)
sed -i -E \
    -e "s#(ghcr\\\\?\.io)/fluxerapp/#\1/$owner/#g" \
    -e "s#github\.com/fluxerapp/fluxer(/releases|\")#github.com/$repo\1#g" \
    -e "s#https://fluxer\.dev/rexctl/release\.json#https://github.com/$repo/releases/latest/download/rexctl-index.json#g" \
    "${files[@]}"
echo "stamped $repo into ${#files[@]} files"
