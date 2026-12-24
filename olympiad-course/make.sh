#!/bin/sh
# Words, voice, pictures and the check of some lessons: ./make.sh m1 M1.2 M1.3 ...
cd "$(dirname "$0")"; m=$1; shift
./t build $m "$@" && ./t voice "$@" && ./t build $m "$@" > /dev/null && ./t check "$@"
