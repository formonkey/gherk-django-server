#!/usr/bin/env bash

# Extract commit message
COMMIT_MSG_FILE=$1
COMMIT_MSG=$(cat "$COMMIT_MSG_FILE")

# Detect commit type
if [[ $COMMIT_MSG =~ ^feat(\(.+\))?:.+ ]]; then
    echo "🚀 Feature commit detected - bumping MINOR version"
    npm version minor --no-git-tag-version
elif [[ $COMMIT_MSG =~ ^fix(\(.+\))?:.+ ]] || [[ $COMMIT_MSG =~ ^perf(\(.+\))?:.+ ]]; then
    echo "🐛 Fix/Performance commit detected - bumping PATCH version"
    npm version patch --no-git-tag-version
else
    echo "ℹ️  No version bump needed for this commit type"
    exit 0
fi

# Update version in Python files
npm run version

# Stage the updated files
git add package.json backend/core/version.py

echo "✅ Version updated and staged"
