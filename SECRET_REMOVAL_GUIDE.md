# Removing Secrets from Git History

## ⚠️ IMPORTANT: Your API Key Was Exposed

Your Anthropic API key was hardcoded in `backend.py` in a previous commit. 

**GOOD NEWS**: The push to GitHub failed, so the secret was never uploaded publicly!

## Step 1: Revoke the Exposed API Key

**⚠️ DO THIS FIRST**: Even though it wasn't pushed, you should revoke the exposed API key and generate a new one:

1. Go to https://console.anthropic.com/
2. Navigate to API Keys
3. Delete/revoke the compromised key (starts with `sk-ant-api03-...`)
4. Generate a new API key
5. Update your `.env` file with the new key

## Step 2: Fix Your Git History

Run these commands to rewrite the commit without the hardcoded key:

```bash
# Reset to before the bad commit (keeps your changes)
git reset --soft HEAD~1

# Now commit again (the current staged changes already have the fix)
git add -A
git commit -m "Initial commit - API key secured in .env"

# Push to GitHub
git push origin main
```

## What This Does:

1. **`git reset --soft HEAD~1`**: 
   - Moves HEAD back one commit
   - Keeps all your changes staged
   - Removes the commit with the hardcoded key from history

2. **`git add -A && git commit`**: 
   - Creates a new clean commit
   - This time with the API key properly in `.env`

3. **`git push origin main`**: 
   - Pushes the clean history to GitHub

## Prevention for Future:

✅ Always use `.env` files for secrets
✅ Verify `.env` is in `.gitignore` before committing
✅ Use `git diff --cached` to review what you're committing
✅ Consider using pre-commit hooks to scan for secrets

## Alternative: If You Had Already Pushed

If the commit had been pushed to GitHub, you would need to:

```bash
# Use git filter-branch or BFG Repo-Cleaner
git filter-branch --force --index-filter \
  "git rm --cached --ignore-unmatch backend.py" \
  --prune-empty --tag-name-filter cat -- --all

# Force push
git push origin --force --all
```

But since your push failed, the simple reset method above is perfect!

## Verify Before Pushing

Before pushing, verify the API key is not in your code:

```bash
# Check that backend.py uses os.getenv
grep -n "api_key" backend.py

# Make sure .env is ignored
git ls-files | grep .env
# (should NOT show .env, only .env.example)

# Review what will be committed
git diff HEAD~1
```
