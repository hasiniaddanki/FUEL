#!/bin/bash

# Helper script to push to GitHub with Personal Access Token
# Usage: ./push_to_github.sh YOUR_GITHUB_TOKEN

if [ -z "$1" ]; then
    echo "❌ Error: No token provided"
    echo ""
    echo "📋 How to use this script:"
    echo "   1. Create a Personal Access Token at: https://github.com/settings/tokens"
    echo "   2. Copy your token"
    echo "   3. Run: ./push_to_github.sh YOUR_TOKEN"
    echo ""
    echo "Or manually run:"
    echo "   git push https://YOUR_TOKEN@github.com/HASINIAASHRITHA/fuel.git main"
    exit 1
fi

TOKEN=$1
REPO_URL="https://${TOKEN}@github.com/HASINIAASHRITHA/fuel.git"

echo "🚀 Pushing to GitHub..."
echo ""

# Push to GitHub
git push "$REPO_URL" main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ Successfully pushed to GitHub!"
    echo "🌐 View your repository at: https://github.com/HASINIAASHRITHA/fuel"
    echo ""
    echo "📌 Setting up remote for future pushes..."
    git remote set-url origin "$REPO_URL"
    echo "✅ Remote URL updated. You can now use 'git push' without the token in the command."
else
    echo ""
    echo "❌ Push failed. Please check:"
    echo "   1. Your token is valid and has 'repo' permissions"
    echo "   2. The repository exists: https://github.com/HASINIAASHRITHA/fuel"
    echo "   3. You have write access to the repository"
fi
