# macOS Cleanup Tool 🧹

[![Buy Me a Coffee](https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png)](https://buymeacoffee.com/goofoo)

**All-in-one macOS system cleaning, optimization, and maintenance tool.**

A comprehensive Python GUI application that helps you free up disk space, remove junk files, clear caches, and optimize your Mac's performance with an easy-to-use interface.

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Platform: macOS](https://img.shields.io/badge/platform-macOS-lightgrey.svg)]()

---

## 🎯 Features

### 📊 System Dashboard
- Real-time disk space monitoring
- Memory usage display
- Space saved tracking
- System status overview

### 🧹 Cleaning Categories

#### 1️⃣ System Cleanup
- **Trash** - Empty system and user trash
- **Temporary Files** - Clear `/tmp` and temp directories
- **Old Logs** - Remove system logs older than 30 days
- **Crash Reports** - Clear application crash logs
- **Diagnostic Data** - Remove system diagnostic reports
- **Downloads** - Clean old downloads folder

#### 2️⃣ Cache Cleaning
- **System Caches** - `/Library/Caches`
- **User Caches** - `~/Library/Caches`
- **Font Caches** - Rebuild font cache
- **DNS Cache** - Flush DNS cache
- **Developer Caches:**
  - Xcode Derived Data & Archives
  - Docker cache and images
  - Homebrew cache
  - npm/Yarn cache
  - pip cache
  - CocoaPods cache

#### 3️⃣ Log Management
- **System Logs** - `/var/log`
- **User Logs** - `~/Library/Logs`
- **Installation Logs** - Software install logs
- **Crash Reports** - Application crash logs
- **Old Logs** - Configurable age (7 or 30 days)

#### 4️⃣ Application Management
- **Startup Items** - View LaunchAgents/LaunchDaemons
- **Unused Apps** - Find apps not opened in X days
- **Leftover Files** - Find preference files from uninstalled apps
- **Large Files** - Find files >500MB
- **Duplicate Finder** - Scan for duplicate files

#### 5️⃣ Browser Data
- **Safari** - Cache, history, cookies, downloads
- **Chrome** - Cache, history, cookies
- **Firefox** - Cache, history, cookies

#### 6️⃣ Advanced Tools
- **Memory Purge** - Free inactive RAM
- **Spotlight** - Rebuild or stop indexing
- **Permissions** - Disk permission repair
- **Safe Cleanup** - Conservative cleaning mode
- **☢️ Nuclear Option** - Aggressive cleanup (use with caution!)

---

## 🚀 Installation & Usage

### Option 1: Run from Source (Recommended)

1. **Clone the repository**
   ```bash
   git clone https://github.com/kbaker827/macos-cleanup-tool.git
   cd macos-cleanup-tool
   ```

2. **Run the tool**
   ```bash
   ./run_cleanup.sh
   ```
   Or directly:
   ```bash
   python3 macos_cleanup.py
   ```

### Option 2: Build macOS App Bundle

```bash
# Install py2app
pip3 install py2app

# Build app
python3 build_app.py

# Install
# Drag 'dist/macOS Cleanup Tool.app' to Applications folder
```

---

## 📖 How to Use

### Quick Clean
1. Click **"🧹 Quick Clean"** button
2. Tool automatically cleans safe items
3. Review results in log

### Smart Scan
1. Click **"🔍 Smart Scan"** button
2. Tool analyzes system for cleanable files
3. Review findings and select items to clean

### Custom Cleanup
1. Select category tab (System, Caches, Logs, etc.)
2. Check items you want to clean
3. Click **"🧹 Clean Selected Items"**
4. Review results

### Free Up Space
1. Click **"💾 Free Up Space"**
2. Opens macOS Storage Management
3. Use Apple's built-in tools for additional cleanup

---

## ⚠️ Important Notes

### Safety First
- **Safe Cleanup Mode** only cleans known-safe items
- **Nuclear Option** is aggressive - read prompts carefully
- Always review what will be deleted before confirming

### Permissions
Some operations require Administrator access:
- Emptying other users' trash
- Cleaning system-wide caches
- Modifying system logs
- Flushing DNS cache

### What NOT to Clean
The tool is designed to avoid:
- Your documents and photos
- Application binaries
- System files required for boot
- User preferences (unless explicitly selected)

---

## 🔧 System Requirements

- **macOS:** 10.14 (Mojave) or later
- **Python:** 3.7+ (if running from source)
- **Architecture:** Intel or Apple Silicon (Universal)
- **Permissions:** Admin access for some features

---

## 📁 What Gets Cleaned

### Trash
```
~/.Trash
~/.local/share/Trash
```

### Caches
```
~/Library/Caches
/Library/Caches
/System/Library/Caches
/private/var/folders/
```

### Logs
```
/var/log
~/Library/Logs
/Library/Logs
```

### Developer Files
```
~/Library/Developer/Xcode/DerivedData
~/Library/Containers/com.docker.docker
~/Library/Caches/Homebrew
~/.npm/_cacache
~/.yarn/cache
~/.cache/pip
```

### Browser Data
```
~/Library/Caches/com.apple.Safari
~/Library/Caches/Google/Chrome
~/Library/Caches/Firefox/Profiles
```

---

## 🛠️ Technical Details

### Architecture
- **GUI Framework:** Python tkinter
- **System Integration:** osascript, subprocess
- **File Operations:** shutil, pathlib
- **Threading:** threading module (UI stays responsive)

### No External Dependencies
Uses only Python standard library:
- `tkinter` - GUI
- `subprocess` - System commands
- `shutil` - File operations
- `os`/`pathlib` - Path handling
- `threading` - Background tasks

### Safety Features
- Confirmation dialogs for destructive operations
- Safe mode for cautious cleaning
- Detailed logging of all operations
- Progress tracking
- Cancellation support

---

## 🎨 Interface Overview

```
┌─────────────────────────────────────────────────────────────┐
│  🧹 macOS Cleanup Tool          [Disk: 45GB free]           │
├─────────────────────────────────────────────────────────────┤
│ [🔍 Smart Scan] [🧹 Quick Clean] [🗑️ Empty Trash]          │
├─────────────────────────────────────────────────────────────┤
│  System | Caches | Logs | Apps | Browsers | Advanced        │
├─────────────────────────────────────────────────────────────┤
│  ☑️ Empty Trash                    Remove trash items       │
│  ☑️ Clean Caches                   Clear user caches        │
│  ☐ Clean Downloads                 Remove old downloads     │
│                                                              │
│  [🧹 Clean Selected Items]                                  │
├─────────────────────────────────────────────────────────────┤
│  Activity Log                                               │
│  [12:34:56] Starting cleanup...                            │
│  [12:34:57] Emptying trash...                              │
│  [12:35:02] ✓ Trash emptied (1.2 GB)                       │
│                                                              │
│  [📋 Copy] [💾 Save] [🗑️ Clear]    Space Saved: 1.2 GB      │
└─────────────────────────────────────────────────────────────┘
```

---

## 🐛 Troubleshooting

### "Python not found"
```bash
# Install Python 3
brew install python3

# Or download from python.org
```

### "Permission denied"
Some features require admin access. The tool will prompt when needed.

### Cleanup not freeing space
- Empty Trash after cleanup
- Restart applications that may be caching
- Some files require system restart to fully clear

### App won't start
```bash
# Check Python version
python3 --version

# Should be 3.7 or higher

# Run with explicit Python
python3 macos_cleanup.py
```

---

## 🤝 Contributing

Contributions welcome! Areas for improvement:
- Additional cleanup categories
- Better duplicate detection
- Scheduled cleanups
- Command-line interface
- More browser support
- Localization

---

## 📝 License

MIT License - Free to use, modify, and distribute.

See [LICENSE](LICENSE) file for details.

---

## 🙏 Credits

Created for macOS users who want:
- Easy system maintenance
- Disk space recovery
- Performance optimization
- Privacy protection

---

## 🔗 Links

- **Repository:** https://github.com/kbaker827/macos-cleanup-tool
- **Issues:** https://github.com/kbaker827/macos-cleanup-tool/issues
- **Releases:** https://github.com/kbaker827/macos-cleanup-tool/releases

---

## 💡 Tips for Best Results

1. **Close applications** before cleaning their caches
2. **Save your work** - cleaning may require restart
3. **Run regularly** - monthly cleanup recommended
4. **Check logs** - review what was cleaned
5. **Use Safe Mode** first if unsure

---

**Keep your Mac clean and fast! 🚀**

*Star this repo if it helps you ⭐*
