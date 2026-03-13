# GitHub Upload Guide: Step-by-Step Instructions

This guide provides complete instructions for uploading your codebase to GitHub, including best practices for security and file management.

## Prerequisites
- Git installed on your system
- GitHub account created
- Your project code ready in a local directory

## Step 1: Configure Git Credentials

Set up your Git identity (only needed once per machine):

```bash
git config --global user.name "your-github-username"
git config --global user.email "your-email@domain.com"
```

**Example:**
```bash
git config --global user.name "rma-majeed"
git config --global user.email "abdulMajeed.ravutharMohideen@cognizant.com"
```

**Verify configuration:**
```bash
git config --global --list | findstr user
```

## Step 2: Prepare Your Project

### 2.1 Create/Update .gitignore File

Create a `.gitignore` file in your project root to exclude sensitive and unnecessary files:

```gitignore
# Python virtual environment
venv/
env/
ENV/

# Python byte-compiled files
__pycache__/
*.py[cod]
*$py.class

# Distribution / packaging
dist/
build/
*.egg-info/

# Local development settings
.env
.env.local
.env.production

# IDE files
.idea/
.vscode/
*.swp
*.swo

# System files
.DS_Store
Thumbs.db

# Windows Zone Identifier files
*:Zone.Identifier
*.Zone.Identifier

# Database files (optional - remove # if you want to exclude)
# *.db
# *.sqlite3

# Log files
*.log
logs/

# Temporary files
*.tmp
*.temp
```

### 2.2 Remove Sensitive Files

**IMPORTANT:** Before proceeding, manually delete any sensitive files:
- `.env` files containing API keys, passwords, or secrets
- Database files with sensitive data (if needed)
- Any files with personal information

## Step 3: Initialize Git Repository

Navigate to your project directory and initialize Git:

```bash
cd /path/to/your/project
git init
```

## Step 4: Stage and Commit Files

### 4.1 Check Status
```bash
git status
```

### 4.2 Add Files to Staging
```bash
git add .
```

### 4.3 Remove Unwanted Files (if accidentally staged)
```bash
# Remove specific files
git rm --cached filename

# Remove directories
git rm --cached -r directory_name

# Remove all and start over
git reset
```

### 4.4 Create Initial Commit
```bash
git commit -m "Initial commit: [Brief description of your project]

- [Key feature 1]
- [Key feature 2]
- [Key feature 3]"
```

**Example:**
```bash
git commit -m "Initial commit: PDF Agent RAG System Phase 2.1

- Complete PDF processing and RAG system
- ChromaDB integration with hybrid search
- Image processing capabilities
- Comprehensive technical documentation"
```

## Step 5: Create GitHub Repository

1. Go to [GitHub.com](https://github.com) and log in
2. Click the **"+"** icon in the top right corner
3. Select **"New repository"**
4. Fill in repository details:
   - **Repository name:** `Your_Project_Name`
   - **Description:** Brief description of your project
   - **Visibility:** Choose Public or Private
   - **DO NOT** initialize with README, .gitignore, or license (since you already have these)
5. Click **"Create repository"**

## Step 6: Connect Local Repository to GitHub

Add your GitHub repository as the remote origin:

```bash
git remote add origin https://github.com/your-username/your-repository-name.git
```

**Example:**
```bash
git remote add origin https://github.com/rma-majeed/PDF_Agent.git
```

**Verify remote connection:**
```bash
git remote -v
```

## Step 7: Push Code to GitHub

Push your code to GitHub:

```bash
git push -u origin master
```

Or if using main branch:
```bash
git push -u origin main
```

## Step 8: Cleanup (Optional)

### Remove Zone.Identifier Files
If you have Windows Zone.Identifier files that were committed:

```bash
# Stage deletions
git add -A

# Commit cleanup
git commit -m "Clean up: Remove Zone.Identifier files and update .gitignore"

# Push changes
git push
```

## Future Updates

For subsequent updates to your repository:

```bash
# Check status
git status

# Add changes
git add .

# Or add specific files
git add filename.py

# Commit changes
git commit -m "Descriptive commit message"

# Push to GitHub
git push
```

## Common Issues and Solutions

### Issue 1: Large Files
If you have files larger than 100MB:
- Use Git LFS (Large File Storage)
- Or exclude them in .gitignore

### Issue 2: Authentication Errors
- Use GitHub Personal Access Tokens instead of passwords
- Or set up SSH keys for authentication

### Issue 3: Merge Conflicts
```bash
# Pull latest changes first
git pull origin master

# Resolve conflicts in files
# Then commit and push
git commit -m "Resolve merge conflicts"
git push
```

### Issue 4: Accidentally Committed Sensitive Data
```bash
# Remove from staging (before commit)
git rm --cached sensitive-file.txt

# Remove from history (after commit) - USE WITH CAUTION
git filter-branch --force --index-filter 'git rm --cached --ignore-unmatch sensitive-file.txt' --prune-empty --tag-name-filter cat -- --all
```

## Best Practices

1. **Always check .gitignore** before your first commit
2. **Never commit sensitive data** like API keys, passwords, or personal information
3. **Use descriptive commit messages** that explain what changed and why
4. **Commit frequently** with small, logical changes
5. **Pull before pushing** if collaborating with others
6. **Review changes** with `git status` and `git diff` before committing
7. **Use branches** for new features or experiments
8. **Keep your repository organized** with clear folder structures

## Quick Reference Commands

```bash
# Basic workflow
git status                  # Check repository status
git add .                   # Stage all changes
git commit -m "message"     # Commit with message
git push                    # Push to remote repository

# Information commands
git log                     # View commit history
git diff                    # See unstaged changes
git remote -v               # View remote repositories

# Undo commands
git restore filename        # Discard changes in working directory
git reset HEAD filename     # Unstage file
git reset --soft HEAD~1     # Undo last commit (keep changes)
git reset --hard HEAD~1     # Undo last commit (discard changes)
```

## Repository URL Format

Your repository will be accessible at:
```
https://github.com/your-username/your-repository-name
```

**Example:**
```
https://github.com/rma-majeed/PDF_Agent
```

---

## Notes

- This guide assumes you're using the default `master` branch. Some repositories use `main` as the default branch.
- Always double-check that sensitive information is not included before pushing to public repositories.
- For private repositories, you have more flexibility with what you include, but it's still good practice to exclude unnecessary files.

**Created:** January 2025  
**Last Updated:** January 2025  
**Version:** 1.0 