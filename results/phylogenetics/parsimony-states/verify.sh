set -eu
cd "$(dirname "$0")"
bash audit.sh
python3 paired_paths.py
