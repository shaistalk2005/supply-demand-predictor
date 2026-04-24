# Step-by-Step Guide: Push Your Project to GitHub

## Prerequisites
1. Create a GitHub account at https://github.com
2. Create a new repository on GitHub (empty, no README)
3. Have Git Bash installed

---

## Step 1: Open Git Bash

Navigate to your project folder in Git Bash:

```bash
cd "C:/Users/hp/Desktop/final project of 6th sem[SSV]/project"
```

Or if that doesn't work, try:
```bash
cd /c/Users/hp/Desktop/final\ project\ of\ 6th\ sem\[SSV\]/project
```

---

## Step 2: Configure Git (First Time Only)

Set your Git username:
```bash
git config --global user.name "shaistx"
```

Set your Git email:
```bash
git config --global user.email "your_email@example.com"
```

Verify configuration:
```bash
git config --global user.name
git config --global user.email
```

---

## Step 3: Initialize Git Repository

```bash
git init
```

---

## Step 4: Check Git Status

```bash
git status
```

You should see all your project files listed as "Untracked files"

---

## Step 5: Add All Files to Staging

```bash
git add .
```

Verify files are staged:
```bash
git status
```

Now files should show as "Changes to be committed" (green)

---

## Step 6: Create First Commit

```bash
git commit -m "Initial commit - RetailAI project ready for deployment"
```

---

## Step 7: Rename Branch to 'main' (if needed)

```bash
git branch -M main
```

---

## Step 8: Add Remote Repository

Replace `YOUR_USERNAME` and `YOUR_REPO` with your actual GitHub username and repository name:

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
```

**Example:**
```bash
git remote add origin https://github.com/shaistx/retailai.git
```

Verify remote was added:
```bash
git remote -v
```

---

## Step 9: Push to GitHub

For the first push:
```bash
git push -u origin main
```

---

## Step 10: Verify on GitHub

1. Go to https://github.com/YOUR_USERNAME/YOUR_REPO
2. You should see all your files pushed!

---

## Complete Command Sequence (Copy & Paste)

If you want to do it all at once, copy and paste these one by one:

```bash
cd "/c/Users/hp/Desktop/final project of 6th sem[SSV]/project"
```

```bash
git config --global user.name "shaistx"
```

```bash
git config --global user.email "your_email@example.com"
```

```bash
git init
```

```bash
git status
```

```bash
git add .
```

```bash
git commit -m "Initial commit - RetailAI ready for Vercel deployment"
```

```bash
git branch -M main
```

```bash
git remote add origin https://github.com/shaistx/YOUR_REPO_NAME.git
```

```bash
git push -u origin main
```

---

## Troubleshooting

### Error: "fatal: not a git repository"
**Solution:** Run `git init` first

### Error: "Permission denied" when pushing
**Solution:** You may need to use GitHub Personal Access Token instead of password
1. Go to https://github.com/settings/tokens
2. Create new token with `repo` permissions
3. Use token as password when prompted

### Error: "Remote already exists"
**Solution:** Remove old remote first:
```bash
git remote remove origin
git remote add origin https://github.com/shaistx/YOUR_REPO_NAME.git
```

### Error: fatal: 'origin' does not appear to be a 'git' repository
**Solution:** Make sure the remote URL is correct:
```bash
git remote -v
```

If wrong, remove and re-add:
```bash
git remote remove origin
git remote add origin https://github.com/shaistx/YOUR_REPO_NAME.git
```

---

## After First Push: Future Updates

For any future changes:

```bash
git add .
git commit -m "Your message here"
git push
```

---

## Next Step: Deploy to Vercel

After pushing to GitHub, go to https://vercel.com and import this repository!

See `DEPLOY_TO_VERCEL.md` for Vercel deployment steps.

---

**Happy pushing! 🚀**
