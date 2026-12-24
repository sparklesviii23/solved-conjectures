#!/bin/bash
# usage: lim.sh SECONDS CMD...   kills CMD if wall time > SECONDS or RSS > 4 GB
T=$1; shift
exec 3<&0; "$@" <&3 &
P=$!
S=0
while kill -0 $P 2>/dev/null; do
  R=$(ps -o rss= -p $P 2>/dev/null | tr -d ' ')
  if [ -n "$R" ] && [ "$R" -gt 4000000 ]; then echo "KILLED: RSS $R KB" >&2; kill -9 $P; break; fi
  if [ $S -ge $((T*5)) ]; then echo "KILLED: time" >&2; kill -9 $P; break; fi
  sleep 0.2; S=$((S+1))
done
wait $P
