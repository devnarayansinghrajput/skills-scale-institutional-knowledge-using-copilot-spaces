# Setup Instructions — Install Required Software

## What You Need to Install

Based on the project requirements, you need to install these tools from your company software portal:

### 1. **Python** (Required)
- **Why**: The project uses Python for validation scripts and development.
- **Minimum version**: Python 3.11 or higher
- **Download from**: Company portal → Search "Python" → Download installer

### 2. **Node.js & npm** (Optional, but recommended)
- **Why**: Needed for markdown linting and link checking tools.
- **Minimum version**: Node.js 18+ (includes npm)
- **Download from**: Company portal → Search "Node.js" → Download installer

### 3. **Git** (Recommended, likely already installed)
- **Why**: Version control for the repository
- **Download from**: Company portal → Search "Git" → Download installer

---

## Installation Steps

### Step 1: Open Company Software Portal
1. Open your web browser
2. Go to your company's software portal / app store
3. Log in with your company credentials

### Step 2: Find and Download Python
1. Search for "Python" in the portal
2. Look for version **3.11** or **3.13** (latest stable)
3. Click **Download**
4. Save the installer to your Downloads folder

### Step 3: Install Python
1. Open **Downloads** folder
2. Double-click the Python installer (e.g., `python-3.13.exe`)
3. ⚠️ **IMPORTANT**: Check the box **"Add Python to PATH"**
4. Click **Install Now**
5. Wait for installation to complete
6. Click **Close**

### Step 4: Verify Python Installation
Open PowerShell and run:
```powershell
python --version
py --version
```

You should see output like: `Python 3.11.x` or `Python 3.13.x`

### Step 5: (Optional) Find and Download Node.js
1. Search for "Node.js" in your company portal
2. Download version **18 LTS** or **20 LTS**
3. Double-click the installer and follow the prompts
4. Node.js will automatically add npm to PATH

### Step 6: Verify Node.js & npm Installation
Open PowerShell and run:
```powershell
node --version
npm --version
```

You should see version numbers like: `v18.x.x` and `9.x.x`

---

## After Installation

Once Python (and optionally Node.js/npm) are installed, you can run validation locally:

### Run Local Validation
```powershell
cd C:\Users\10840282\repo\skills-scale-institutional-knowledge-using-copilot-spaces
py tests/test_repo.py
```

Expected output:
```
Running repo validation checks...

✓ All markdown files look good (basic checks passed)
✓ All chat-mode JSON files valid

✅ All checks passed!
```

### (Optional) Install Development Tools
If you want markdown linting, install npm tools:
```powershell
npm install -g markdownlint-cli markdown-link-check
markdownlint "**/*.md"
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| "python: command not found" | Reinstall Python and **check "Add to PATH"** during installation |
| "py: command not found" | Use `python` instead (requires PATH setup) |
| "node: command not found" | Reinstall Node.js or add to PATH manually |
| Permission denied | Right-click installer → **Run as Administrator** |
| Can't find software in portal | Search variations: "Python 3", "Py", "Node", "Node.js LTS" |

---

## Summary Checklist

- [ ] Found Python in company portal
- [ ] Downloaded Python installer
- [ ] Installed Python (checked "Add to PATH")
- [ ] Verified: `py --version` works
- [ ] (Optional) Downloaded & installed Node.js
- [ ] (Optional) Verified: `node --version` and `npm --version` work
- [ ] Ran `py tests/test_repo.py` successfully

Once done, reply and I can help you with next steps!
