#!/usr/bin/env python3
"""
Build macOS app bundle using py2app
Requires: pip install py2app
"""

import subprocess
import sys
import os

def build():
    print("Building macOS Cleanup Tool app bundle...")
    print()
    
    # Check for py2app
    try:
        import py2app
    except ImportError:
        print("py2app not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "py2app"])
    
    # Create setup.py for py2app
    setup_content = '''
from setuptools import setup

APP = ['macos_cleanup.py']
DATA_FILES = []
OPTIONS = {
    'argv_emulation': True,
    'packages': [],
    'plist': {
        'CFBundleName': 'macOS Cleanup Tool',
        'CFBundleDisplayName': 'macOS Cleanup Tool',
        'CFBundleIdentifier': 'com.example.macos-cleanup',
        'CFBundleVersion': '1.0.0',
        'CFBundleShortVersionString': '1.0.0',
        'LSUIElement': False,
    }
}

setup(
    app=APP,
    data_files=DATA_FILES,
    options={'py2app': OPTIONS},
    setup_requires=['py2app'],
)
'''
    
    with open('setup.py', 'w') as f:
        f.write(setup_content)
    
    # Build
    subprocess.call([sys.executable, 'setup.py', 'py2app'])
    
    print()
    print("=" * 60)
    print("Build complete!")
    print("=" * 60)
    print()
    print("App bundle location: dist/macOS Cleanup Tool.app")
    print()
    print("To install:")
    print("  1. Open dist/")
    print("  2. Drag 'macOS Cleanup Tool.app' to Applications folder")
    print()

if __name__ == "__main__":
    build()
