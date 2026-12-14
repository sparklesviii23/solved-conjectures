set -eu
cd "$(dirname "$0")"
python3 -IS ../qutrit-adjugate-prices/verify.py
python3 -IS ../qutrit-ellipsoid/verify.py
python3 -IS verify.py
python3 -IS audit.py
