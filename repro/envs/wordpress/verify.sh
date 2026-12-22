#!/bin/sh
# Health check only. Exploit trigger lives in the entry record;
# run it manually in isolation and compare the readback evidence.
set -eu
curl -fsS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:18080/ || true
