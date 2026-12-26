# Put NSD online for free (Render + Neon)

Render free runs the website (React + Django together). Neon free keeps the database
(Render's own free database is deleted after 30 days). Your computer still uses MySQL as before.

## Step 1 - Upload the code to GitHub
1. Create an account at https://github.com and install GitHub Desktop: https://desktop.github.com
2. Unzip the project. In GitHub Desktop: File > Add local repository > choose the `nsd` folder.
3. Click "create a repository" when it asks, then "Create repository".
4. Click "Publish repository" (Private is fine).
`render.yaml` and `build.sh` must be at the top level of the repository.

## Step 2 - Create the database (Neon)
1. Sign up at https://neon.com
2. New project. Name: nsd. Region: AWS Europe (Frankfurt).
3. Click "Connect" and copy the connection string. It starts with `postgresql://`.
   Copy only that address (no `psql` word, no quotes). Keep it secret.

## Step 3 - Deploy on Render
1. Sign up at https://render.com using your GitHub account.
2. New > Blueprint > choose your repository.
3. DATABASE_URL = the Neon string. DEMO_PASSWORD = a strong password you choose (8+ characters).
4. Click Apply / Deploy and wait until the status is "Live" (the first time can take 10 minutes or more).

### If Blueprint does not work (for example it asks for a card): New > Web Service
- Language: Python 3   - Region: Frankfurt   - Instance type: Free
- Build Command: `bash build.sh`
- Start Command: `cd backend && gunicorn config.wsgi:application --bind 0.0.0.0:$PORT --workers 1 --threads 4 --timeout 120`
- Health Check Path: `/api/health/`
- Environment variables:

| Key | Value |
|---|---|
| DATABASE_URL | your Neon string |
| DEMO_PASSWORD | your password |
| SEED_DEMO | true |
| DJANGO_SECRET_KEY | click Generate |
| DJANGO_DEBUG | False |
| AI_PROVIDER | none |
| PYTHON_VERSION | 3.12.8 |
| NODE_VERSION | 22.16.0 |

## Step 4 - Open your system
Open the https://....onrender.com address shown by Render.
Log in as `admin` with your DEMO_PASSWORD (also: ministry, regional.banaadir, dataentry.banaadir).

## Updating later
Change the code, then in GitHub Desktop: Commit, then Push. Render redeploys. Your data stays.

## Good to know
- The free site sleeps after 15 minutes without visitors. The next visit takes about 1 minute.
  Open it a few minutes before a presentation.
- DEMO_PASSWORD is only used the first time the demo data is loaded. Change passwords inside the app after that.
- 3 wrong passwords lock an account. `admin` can unlock others. If `admin` itself is locked,
  run this in Neon > SQL Editor:
  `UPDATE nsd_users SET is_locked = false, failed_login_attempts = 0 WHERE username = 'admin';`

## If the deploy fails
Open Render > Logs and copy the red error lines.
