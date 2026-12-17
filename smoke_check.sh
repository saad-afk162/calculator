#!/bin/bash
set -e

 mkdir -p container-output
 rm -f container-output/smoke-results.csv
 docker run --rm -v "$PWD/data:/data:ro" -v "$PWD/container-output:/output" calculator:ci /data/smoke.csv /output/smoke-results.csv
 diff --strip-trailing-cr data/smoke-expected.csv container-output/smoke-results.csv
 echo "SMOKE CHECK PASSED"
