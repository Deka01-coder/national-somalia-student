#!/usr/bin/env bash
# Render runs this on every deploy.
set -o errexit

echo "== 1/4 Building the React frontend"
cd frontend
npm ci --include=dev
npm run build

echo "== 2/4 Installing Python packages"
cd ../backend
pip install -r requirements.txt

echo "== 3/4 Collecting static files and creating tables"
python manage.py collectstatic --no-input
python manage.py migrate --no-input

echo "== 4/4 Demo data"
if [ "$SEED_DEMO" = "true" ]; then
  if [ ${#DEMO_PASSWORD} -lt 8 ]; then
    echo "ERROR: set DEMO_PASSWORD (at least 8 characters) in Render > Environment"
    exit 1
  fi
  # Does nothing if schools already exist, so your data is not overwritten.
  python manage.py seed_demo --password "$DEMO_PASSWORD" | grep -v "^Demo users"
fi
