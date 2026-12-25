#!/usr/bin/env bash
# Re-download the datasets (data/ is not committed).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p data && cd data

if [ ! -d ml-latest-small ]; then
  curl -sLO https://files.grouplens.org/datasets/movielens/ml-latest-small.zip
  unzip -oq ml-latest-small.zip && rm ml-latest-small.zip
  echo "got movielens"
fi

if [ ! -f yellow_tripdata_2024-01.parquet ]; then
  curl -sLO https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-01.parquet
  curl -sLO https://d37ci6vzurychx.cloudfront.net/misc/taxi_zone_lookup.csv
  echo "got taxi data"
fi

echo "done"
