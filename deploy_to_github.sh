#!/bin/bash
set -e

REPO_DIR="/media/emsi/New Volume/Python/PDF_Agent/Junior_Assistant"
REMOTE_URL="https://github.com/rmamajeed/Knowledge_Graph.git"
BRANCH="main"

cd "$REPO_DIR"

echo "=== Current remotes ==="
git remote -v

echo "=== Checking if 'origin' remote exists ==="
if git remote get-url origin 2>/dev/null; then
    echo "Remote 'origin' exists. Updating URL..."
    git remote set-url origin "$REMOTE_URL"
else
    echo "Adding remote 'origin'..."
    git remote add origin "$REMOTE_URL"
fi

echo "=== Current remote after update ==="
git remote -v

echo "=== Git status ==="
git status --short

echo "=== Staging all files ==="
git add -A

echo "=== Status after staging ==="
git status --short

echo "=== Committing ==="
git diff --cached --quiet || git commit -m "Deploy project to Knowledge_Graph repo"

echo "=== Pushing to GitHub ($BRANCH) ==="
git push -u origin "$BRANCH" --force

echo "=== DONE ==="
