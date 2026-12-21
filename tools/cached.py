"""pypy3 tools/cached.py <unit> <output> <script> [args]: <script> run as __main__, kept from one build to the next
by tools/buildcache.py with the file <output> it writes (build.sh runs tools/classic.py so: build/ajar-classic.pk3)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buildcache                               # noqa: E402

buildcache.main(sys.argv[1:])
