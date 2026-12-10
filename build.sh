#!/bin/bash
# Builds build/ajar.pk3 inside docker (no host tools needed). Design switches
# are passed on: AJAR_HALL=3 ./build.sh
# It runs under PyPy, in the image ajar-build:N (tools/Dockerfile.build), about three times as fast as CPython; the
# packages are the same byte for byte as CPython's (docker run ... ajar-tools python3 tools/build.py; two packages
# compared: tools/pkgdiff.py). DOCKER_ARGS are added to both docker runs, e.g. a memory limit and a folder to build
# into: DOCKER_ARGS="--memory 3g -v $S/pk:/pk" AJAR_OUT=/pk/x.pk3 AJAR_CLASSIC_OUT=/pk/x-classic.pk3 ./build.sh
# No limit of its own: limits are the caller's (DOCKER_ARGS). The memory to expect (2026-12-10): tools/build.py about
# 1.9 GB at its peak (the pictures drawn, the maps made); MAP26's model, only when tools/puzzle26.py changed, 2.1 GB
# in a CPython process of its own before the rest; MAP27's, when tools/puzzle27*.py changed, 0.5 GB in a PyPy one (PLAN.md,
# "The build under PyPy"). --memory 3g is enough; give --memory-swap the same, so that a build over it stops at once
# instead of grinding in swap.
set -e
cd "$(dirname "$0")"
# The image's name carries its version: a change of tools/Dockerfile.build takes the next number, so that an image
# built from the older file is never taken for it. The image may be gone (another project's clean-up removes every
# image no container uses, see tools/smoke.sh): its layers stay in the build cache, so this takes seconds.
IMAGE=ajar-build:2
docker image inspect $IMAGE >/dev/null 2>&1 || docker build -q -t $IMAGE - < tools/Dockerfile.build >/dev/null
docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 $(env | grep -o '^AJAR_[A-Z0-9_]*' | sed 's/^/-e /') \
  -v "$PWD":/work $DOCKER_ARGS $IMAGE pypy3 tools/build.py
# The joined Doom II maps (MAP=CLASSIC; tools/classic.py): made from the player's own doom2.wad, into
# build/ajar-classic.pk3 only, never into ajar.pk3. GZDoom's translation table is read from /opt/gzdoom.
IWAD="${IWAD:-$HOME/.config/gzdoom/doom2.wad}"
if [ -f "$IWAD" ] && [ -f /opt/gzdoom/gzdoom.pk3 ]; then
  docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 $(env | grep -o '^AJAR_[A-Z0-9_]*' | sed 's/^/-e /') \
    -v "$PWD":/work -v "$IWAD":/iwad/doom2.wad:ro -v /opt/gzdoom:/opt/gzdoom:ro $DOCKER_ARGS $IMAGE pypy3 tools/classic.py
else
  echo "no doom2.wad at $IWAD (or no /opt/gzdoom/gzdoom.pk3): build/ajar-classic.pk3, Doom II's maps joined (MAP=CLASSIC), not built"
fi
