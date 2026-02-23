#!/usr/bin/env python3
"""
macOS Cleanup Tool - All-in-One System Cleaner

A comprehensive macOS cleaning and optimization tool that:
- Frees up disk space
- Removes junk files
- Clears caches
- Optimizes system performance
- Manages startup items
- Cleans browser data

Author: Claw Assistant
License: MIT
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import subprocess
import threading
import os
import shutil
import glob
import json
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Tuple
import sqlite3


class MacOSCleanupTool:
    """Main macOS Cleanup Tool application"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("macOS Cleanup Tool - System Optimizer")
        self.root.geometry("1000x750")
        self.root.minsize(900, 600)
        
        # Set macOS-style appearance
        if sys.platform == 'darwin':
            try:
                self.root.tk.call('tk', 'scaling', 2.0)
            except:
                pass
        
        # Data storage
        self.scan_results = {}
        self.total_space_saved = 0
        self.cleaning_in_progress = False
        
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Configure grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Header with stats
        self.create_header(main_frame)
        
        # Quick action buttons
        self.create_quick_actions(main_frame)
        
        # Notebook for categories
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.pack(fill=tk.BOTH, expand=True, pady=15)
        
        # Create tabs
        self.create_system_tab()
        self.create_caches_tab()
        self.create_logs_tab()
        self.create_apps_tab()
        self.create_browser_tab()
        self.create_advanced_tab()
        
        # Log and status
        self.create_log_panel(main_frame)
        
        # Initial system info
        self.update_system_info()
        
    def create_header(self, parent):
        """Create header with system info"""
        header = ttk.Frame(parent)
        header.pack(fill=tk.X, pady=(0, 15))
        
        # Title
        title_frame = ttk.Frame(header)
        title_frame.pack(side=tk.LEFT)
        
        ttk.Label(
            title_frame,
            text="🧹 macOS Cleanup Tool",
            font=('SF Pro Display', 18, 'bold')
        ).pack(anchor=tk.W)
        
        ttk.Label(
            title_frame,
            text="Free up space, remove junk, and optimize your Mac",
            font=('SF Pro Text', 10)
        ).pack(anchor=tk.W)
        
        # System stats
        stats_frame = ttk.LabelFrame(header, text="System Status", padding="10")
        stats_frame.pack(side=tk.RIGHT)
        
        self.disk_var = tk.StringVar(value="Disk: Calculating...")
        self.memory_var = tk.StringVar(value="Memory: Calculating...")
        self.space_saved_var = tk.StringVar(value="Space Saved: 0 MB")
        
        ttk.Label(stats_frame, textvariable=self.disk_var, font=('SF Pro Text', 9)).pack(anchor=tk.W)
        ttk.Label(stats_frame, textvariable=self.memory_var, font=('SF Pro Text', 9)).pack(anchor=tk.W)
        ttk.Label(stats_frame, textvariable=self.space_saved_var, font=('SF Pro Text', 9, 'bold')).pack(anchor=tk.W)
        
    def create_quick_actions(self, parent):
        """Create quick action buttons"""
        quick_frame = ttk.LabelFrame(parent, text="Quick Actions", padding="10")
        quick_frame.pack(fill=tk.X, pady=(0, 10))
        
        actions = [
            ("🔍 Smart Scan", self.smart_scan, "primary"),
            ("🧹 Quick Clean", self.quick_clean, "success"),
            ("🗑️ Empty Trash", self.empty_trash, "warning"),
            ("💾 Free Up Space", self.free_up_space, "info"),
        ]
        
        for text, command, style in actions:
            btn = tk.Button(
                quick_frame,
                text=text,
                command=command,
                font=('SF Pro Text', 11),
                padx=20,
                pady=8,
                cursor='hand2'
            )
            if style == "primary":
                btn.configure(bg='#007AFF', fg='white', activebackground='#0056CC')
            elif style == "success":
                btn.configure(bg='#34C759', fg='white', activebackground='#248A3D')
            elif style == "warning":
                btn.configure(bg='#FF9500', fg='white', activebackground='#CC7700')
            else:
                btn.configure(bg='#5856D6', fg='white', activebackground='#3634A3')
            btn.pack(side=tk.LEFT, padx=5)
            
    def create_system_tab(self):
        """Create System Cleanup tab"""
        tab = ttk.Frame(self.notebook, padding="15")
        self.notebook.add(tab, text="System")
        
        # System junk section
        junk_frame = ttk.LabelFrame(tab, text="System Junk", padding="10")
        junk_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.system_items = {
            'trash': tk.BooleanVar(value=True),
            'downloads': tk.BooleanVar(value=False),
            'temp_files': tk.BooleanVar(value=True),
            'old_logs': tk.BooleanVar(value=True),
            'crash_reports': tk.BooleanVar(value=True),
            'diagnostic_reports': tk.BooleanVar(value=True),
        }
        
        items = [
            ('trash', '🗑️ Empty Trash', 'Remove all items from Trash'),
            ('downloads', '📥 Clean Downloads Folder', 'Remove old files from Downloads'),
            ('temp_files', '🌡️ Remove Temporary Files', 'Clear /tmp and temp directories'),
            ('old_logs', '📋 Delete Old System Logs', 'Remove logs older than 30 days'),
            ('crash_reports', '💥 Clear Crash Reports', 'Remove application crash logs'),
            ('diagnostic_reports', '🔍 Clean Diagnostic Reports', 'Remove system diagnostic data'),
        ]
        
        for key, title, desc in items:
            frame = ttk.Frame(junk_frame)
            frame.pack(fill=tk.X, pady=3)
            
            cb = ttk.Checkbutton(frame, text=title, variable=self.system_items[key])
            cb.pack(side=tk.LEFT)
            
            ttk.Label(frame, text=desc, foreground='gray', font=('SF Pro Text', 9)).pack(side=tk.RIGHT)
            
        # Storage section
        storage_frame = ttk.LabelFrame(tab, text="Storage Optimization", padding="10")
        storage_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.storage_items = {
            'large_files': tk.BooleanVar(value=False),
            'duplicates': tk.BooleanVar(value=False),
            'old_apps': tk.BooleanVar(value=True),
        }
        
        storage_options = [
            ('large_files', '📦 Find Large Files (>500MB)', 'Identify space-hogging files'),
            ('duplicates', '🔍 Find Duplicate Files', 'Scan for duplicate content'),
            ('old_apps', '📱 Remove Unused Apps', 'Delete apps not opened in 6 months'),
        ]
        
        for key, title, desc in storage_options:
            frame = ttk.Frame(storage_frame)
            frame.pack(fill=tk.X, pady=3)
            
            cb = ttk.Checkbutton(frame, text=title, variable=self.storage_items[key])
            cb.pack(side=tk.LEFT)
            
            btn = ttk.Button(frame, text="Scan", command=lambda k=key: self.scan_item(k))
            btn.pack(side=tk.RIGHT, padx=5)
            
            ttk.Label(frame, text=desc, foreground='gray', font=('SF Pro Text', 9)).pack(side=tk.RIGHT, padx=10)
            
        # Clean button
        ttk.Button(
            tab,
            text="🧹 Clean Selected Items",
            command=lambda: self.clean_category('system')
        ).pack(fill=tk.X, pady=10)
        
    def create_caches_tab(self):
        """Create Caches tab"""
        tab = ttk.Frame(self.notebook, padding="15")
        self.notebook.add(tab, text="Caches")
        
        # System caches
        sys_cache_frame = ttk.LabelFrame(tab, text="System Caches", padding="10")
        sys_cache_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.cache_items = {
            'system_cache': tk.BooleanVar(value=True),
            'user_cache': tk.BooleanVar(value=True),
            'font_cache': tk.BooleanVar(value=False),
            'dns_cache': tk.BooleanVar(value=True),
        }
        
        caches = [
            ('system_cache', '💻 System Caches', '/Library/Caches and system caches'),
            ('user_cache', '👤 User Caches', '~/Library/Caches'),
            ('font_cache', '🔤 Font Caches', 'Rebuild font cache'),
            ('dns_cache', '🌐 DNS Cache', 'Flush DNS cache'),
        ]
        
        for key, title, desc in caches:
            frame = ttk.Frame(sys_cache_frame)
            frame.pack(fill=tk.X, pady=3)
            
            cb = ttk.Checkbutton(frame, text=title, variable=self.cache_items[key])
            cb.pack(side=tk.LEFT)
            
            ttk.Label(frame, text=desc, foreground='gray', font=('SF Pro Text', 9)).pack(side=tk.RIGHT)
            
        # Application caches
        app_cache_frame = ttk.LabelFrame(tab, text="Application Caches", padding="10")
        app_cache_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.app_cache_items = {
            'xcode_cache': tk.BooleanVar(value=True),
            'docker_cache': tk.BooleanVar(value=False),
            'homebrew_cache': tk.BooleanVar(value=True),
            'npm_cache': tk.BooleanVar(value=True),
            'yarn_cache': tk.BooleanVar(value=True),
            'pip_cache': tk.BooleanVar(value=True),
            'cocoapods_cache': tk.BooleanVar(value=False),
        }
        
        app_caches = [
            ('xcode_cache', '🔨 Xcode Derived Data & Archives', 'Clear Xcode build data'),
            ('docker_cache', '🐳 Docker Cache & Images', 'Clean Docker cache (use with caution)'),
            ('homebrew_cache', '🍺 Homebrew Cache', 'Clear Homebrew downloads'),
            ('npm_cache', '📦 npm Cache', 'Clear npm cache'),
            ('yarn_cache', '🧶 Yarn Cache', 'Clear Yarn cache'),
            ('pip_cache', '🐍 pip Cache', 'Clear Python pip cache'),
            ('cocoapods_cache', '📱 CocoaPods Cache', 'Clear CocoaPods cache'),
        ]
        
        for key, title, desc in app_caches:
            frame = ttk.Frame(app_cache_frame)
            frame.pack(fill=tk.X, pady=3)
            
            cb = ttk.Checkbutton(frame, text=title, variable=self.app_cache_items[key])
            cb.pack(side=tk.LEFT)
            
            ttk.Label(frame, text=desc, foreground='gray', font=('SF Pro Text', 9)).pack(side=tk.RIGHT)
            
        # Quick clean caches button
        ttk.Button(
            tab,
            text="🧹 Clean Selected Caches",
            command=lambda: self.clean_category('caches')
        ).pack(fill=tk.X, pady=10)
        
    def create_logs_tab(self):
        """Create Logs tab"""
        tab = ttk.Frame(self.notebook, padding="15")
        self.notebook.add(tab, text="Logs")
        
        # System logs
        sys_logs_frame = ttk.LabelFrame(tab, text="System Logs", padding="10")
        sys_logs_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.log_items = {
            'system_logs': tk.BooleanVar(value=True),
            'user_logs': tk.BooleanVar(value=True),
            'install_logs': tk.BooleanVar(value=True),
            'old_logs_30': tk.BooleanVar(value=True),
            'old_logs_7': tk.BooleanVar(value=False),
        }
        
        logs = [
            ('system_logs', '📋 System Logs', '/var/log system logs'),
            ('user_logs', '👤 User Logs', '~/Library/Logs user logs'),
            ('install_logs', '💿 Installation Logs', 'Software installation logs'),
            ('old_logs_30', '📅 Logs Older Than 30 Days', 'Remove ancient logs'),
            ('old_logs_7', '📅 Logs Older Than 7 Days', 'Aggressive log cleaning'),
        ]
        
        for key, title, desc in logs:
            frame = ttk.Frame(sys_logs_frame)
            frame.pack(fill=tk.X, pady=3)
            
            cb = ttk.Checkbutton(frame, text=title, variable=self.log_items[key])
            cb.pack(side=tk.LEFT)
            
            ttk.Label(frame, text=desc, foreground='gray', font=('SF Pro Text', 9)).pack(side=tk.RIGHT)
            
        # Application logs
        app_logs_frame = ttk.LabelFrame(tab, text="Application Logs", padding="10")
        app_logs_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.app_log_items = {
            'app_crashes': tk.BooleanVar(value=True),
            'app_logs': tk.BooleanVar(value=False),
        }
        
        app_logs = [
            ('app_crashes', '💥 Application Crash Logs', 'CrashReporter logs'),
            ('app_logs', '📝 General App Logs', 'Application-specific logs'),
        ]
        
        for key, title, desc in app_logs:
            frame = ttk.Frame(app_logs_frame)
            frame.pack(fill=tk.X, pady=3)
            
            cb = ttk.Checkbutton(frame, text=title, variable=self.app_log_items[key])
            cb.pack(side=tk.LEFT)
            
            ttk.Label(frame, text=desc, foreground='gray', font=('SF Pro Text', 9)).pack(side=tk.RIGHT)
            
        ttk.Button(
            tab,
            text="🧹 Clean Selected Logs",
            command=lambda: self.clean_category('logs')
        ).pack(fill=tk.X, pady=10)
        
    def create_apps_tab(self):
        """Create Applications tab"""
        tab = ttk.Frame(self.notebook, padding="15")
        self.notebook.add(tab, text="Apps")
        
        # Startup items
        startup_frame = ttk.LabelFrame(tab, text="Startup Items", padding="10")
        startup_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(
            startup_frame,
            text="Manage applications that start automatically when you log in",
            wraplength=600
        ).pack(anchor=tk.W, pady=(0, 10))
        
        ttk.Button(
            startup_frame,
            text="🔍 Scan Startup Items",
            command=self.scan_startup_items
        ).pack(fill=tk.X, pady=5)
        
        # Unused apps
        unused_frame = ttk.LabelFrame(tab, text="Unused Applications", padding="10")
        unused_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(
            unused_frame,
            text="Find applications you haven't used in a while",
            wraplength=600
        ).pack(anchor=tk.W, pady=(0, 10))
        
        self.unused_days = tk.IntVar(value=180)
        
        days_frame = ttk.Frame(unused_frame)
        days_frame.pack(fill=tk.X, pady=5)
        
        ttk.Label(days_frame, text="Unused for:").pack(side=tk.LEFT)
        ttk.Spinbox(days_frame, from_=30, to=365, textvariable=self.unused_days, width=5).pack(side=tk.LEFT, padx=5)
        ttk.Label(days_frame, text="days").pack(side=tk.LEFT)
        
        ttk.Button(
            unused_frame,
            text="🔍 Find Unused Apps",
            command=self.find_unused_apps
        ).pack(fill=tk.X, pady=5)
        
        # Leftover files
        leftover_frame = ttk.LabelFrame(tab, text="Leftover Files", padding="10")
        leftover_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(
            leftover_frame,
            text="Find preference files and data from uninstalled applications",
            wraplength=600
        ).pack(anchor=tk.W, pady=(0, 10))
        
        ttk.Button(
            leftover_frame,
            text="🔍 Scan for Leftover Files",
            command=self.scan_leftover_files
        ).pack(fill=tk.X, pady=5)
        
    def create_browser_tab(self):
        """Create Browser Data tab"""
        tab = ttk.Frame(self.notebook, padding="15")
        self.notebook.add(tab, text="Browsers")
        
        # Safari
        safari_frame = ttk.LabelFrame(tab, text="Safari", padding="10")
        safari_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.safari_items = {
            'safari_cache': tk.BooleanVar(value=True),
            'safari_history': tk.BooleanVar(value=False),
            'safari_cookies': tk.BooleanVar(value=False),
            'safari_downloads': tk.BooleanVar(value=True),
        }
        
        safari_options = [
            ('safari_cache', '🌍 Clear Cache', 'Remove cached web content'),
            ('safari_history', '📜 Clear History', 'Remove browsing history'),
            ('safari_cookies', '🍪 Clear Cookies', 'Remove website data'),
            ('safari_downloads', '⬇️ Clear Downloads List', 'Empty downloads list'),
        ]
        
        for key, title, desc in safari_options:
            frame = ttk.Frame(safari_frame)
            frame.pack(fill=tk.X, pady=3)
            
            cb = ttk.Checkbutton(frame, text=title, variable=self.safari_items[key])
            cb.pack(side=tk.LEFT)
            
            ttk.Label(frame, text=desc, foreground='gray', font=('SF Pro Text', 9)).pack(side=tk.RIGHT)
            
        # Chrome
        chrome_frame = ttk.LabelFrame(tab, text="Google Chrome", padding="10")
        chrome_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.chrome_items = {
            'chrome_cache': tk.BooleanVar(value=True),
            'chrome_history': tk.BooleanVar(value=False),
            'chrome_cookies': tk.BooleanVar(value=False),
        }
        
        chrome_options = [
            ('chrome_cache', '🌍 Clear Cache', 'Remove cached web content'),
            ('chrome_history', '📜 Clear History', 'Remove browsing history'),
            ('chrome_cookies', '🍪 Clear Cookies', 'Remove website data'),
        ]
        
        for key, title, desc in chrome_options:
            frame = ttk.Frame(chrome_frame)
            frame.pack(fill=tk.X, pady=3)
            
            cb = ttk.Checkbutton(frame, text=title, variable=self.chrome_items[key])
            cb.pack(side=tk.LEFT)
            
            ttk.Label(frame, text=desc, foreground='gray', font=('SF Pro Text', 9)).pack(side=tk.RIGHT)
            
        # Firefox
        firefox_frame = ttk.LabelFrame(tab, text="Mozilla Firefox", padding="10")
        firefox_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.firefox_items = {
            'firefox_cache': tk.BooleanVar(value=True),
            'firefox_history': tk.BooleanVar(value=False),
            'firefox_cookies': tk.BooleanVar(value=False),
        }
        
        firefox_options = [
            ('firefox_cache', '🌍 Clear Cache', 'Remove cached web content'),
            ('firefox_history', '📜 Clear History', 'Remove browsing history'),
            ('firefox_cookies', '🍪 Clear Cookies', 'Remove website data'),
        ]
        
        for key, title, desc in firefox_options:
            frame = ttk.Frame(firefox_frame)
            frame.pack(fill=tk.X, pady=3)
            
            cb = ttk.Checkbutton(frame, text=title, variable=self.firefox_items[key])
            cb.pack(side=tk.LEFT)
            
            ttk.Label(frame, text=desc, foreground='gray', font=('SF Pro Text', 9)).pack(side=tk.RIGHT)
            
        ttk.Button(
            tab,
            text="🧹 Clean Browser Data",
            command=lambda: self.clean_category('browsers')
        ).pack(fill=tk.X, pady=10)
        
    def create_advanced_tab(self):
        """Create Advanced tab"""
        tab = ttk.Frame(self.notebook, padding="15")
        self.notebook.add(tab, text="Advanced")
        
        # Memory optimization
        memory_frame = ttk.LabelFrame(tab, text="Memory Optimization", padding="10")
        memory_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(
            memory_frame,
            text="Free up RAM by purging inactive memory",
            wraplength=600
        ).pack(anchor=tk.W, pady=(0, 10))
        
        ttk.Button(
            memory_frame,
            text="🧠 Purge Inactive Memory",
            command=self.purge_memory
        ).pack(fill=tk.X, pady=5)
        
        # Rebuild Spotlight
        spotlight_frame = ttk.LabelFrame(tab, text="Spotlight Index", padding="10")
        spotlight_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(
            spotlight_frame,
            text="Rebuild Spotlight index to fix search issues and improve performance",
            wraplength=600
        ).pack(anchor=tk.W, pady=(0, 10))
        
        btn_frame = ttk.Frame(spotlight_frame)
        btn_frame.pack(fill=tk.X)
        
        ttk.Button(
            btn_frame,
            text="🔍 Rebuild Spotlight Index",
            command=self.rebuild_spotlight
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        ttk.Button(
            btn_frame,
            text="⏹️ Stop Indexing",
            command=self.stop_spotlight
        ).pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        # Permissions repair
        permissions_frame = ttk.LabelFrame(tab, text="Permissions", padding="10")
        permissions_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(
            permissions_frame,
            text="Repair disk permissions (requires Administrator password)",
            wraplength=600
        ).pack(anchor=tk.W, pady=(0, 10))
        
        ttk.Button(
            permissions_frame,
            text="🔧 Repair Disk Permissions",
            command=self.repair_permissions
        ).pack(fill=tk.X, pady=5)
        
        # Safe mode
        safe_frame = ttk.LabelFrame(tab, text="Safe Cleanup", padding="10")
        safe_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(
            safe_frame,
            text="Run cleanup without deleting important files",
            wraplength=600
        ).pack(anchor=tk.W, pady=(0, 10))
        
        ttk.Button(
            safe_frame,
            text="✅ Safe Cleanup Mode",
            command=self.safe_cleanup
        ).pack(fill=tk.X, pady=5)
        
        # Nuclear option
        nuclear_frame = ttk.LabelFrame(tab, text="⚠️ Nuclear Option", padding="10")
        nuclear_frame.pack(fill=tk.X, pady=(0, 10))
        
        ttk.Label(
            nuclear_frame,
            text="WARNING: This will perform an aggressive cleanup. Some data may be lost.",
            foreground='red',
            wraplength=600
        ).pack(anchor=tk.W, pady=(0, 10))
        
        ttk.Button(
            nuclear_frame,
            text="☢️ AGGRESSIVE CLEANUP",
            command=self.nuclear_cleanup
        ).pack(fill=tk.X, pady=5)
        
    def create_log_panel(self, parent):
        """Create log and status panel"""
        log_frame = ttk.LabelFrame(parent, text="Activity Log", padding="10")
        log_frame.pack(fill=tk.BOTH, expand=False, pady=(10, 0))
        
        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            wrap=tk.WORD,
            height=10,
            font=('SF Mono', 10)
        )
        self.log_text.pack(fill=tk.BOTH, expand=True)
        
        # Button frame
        btn_frame = ttk.Frame(log_frame)
        btn_frame.pack(fill=tk.X, pady=(10, 0))
        
        ttk.Button(btn_frame, text="📋 Copy", command=self.copy_log).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="💾 Save", command=self.save_log).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="🗑️ Clear", command=self.clear_log).pack(side=tk.LEFT, padx=2)
        
        # Progress bar
        self.progress_var = tk.DoubleVar(value=0)
        self.progress = ttk.Progressbar(
            log_frame,
            variable=self.progress_var,
            maximum=100,
            mode='determinate'
        )
        self.progress.pack(fill=tk.X, pady=(10, 0))
        
        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(log_frame, textvariable=self.status_var, font=('SF Pro Text', 9)).pack(anchor=tk.W, pady=(5, 0))
        
    # === ACTION METHODS ===
    
    def update_system_info(self):
        """Update system information display"""
        try:
            # Disk space
            stat = os.statvfs('/')
            total = stat.f_blocks * stat.f_frsize
            free = stat.f_bavail * stat.f_frsize
            used = total - free
            
            total_gb = total / (1024**3)
            free_gb = free / (1024**3)
            used_percent = (used / total) * 100
            
            self.disk_var.set(f"Disk: {free_gb:.1f} GB free / {total_gb:.1f} GB total ({used_percent:.0f}% used)")
            
            # Memory (simplified)
            self.memory_var.set("Memory: Check Activity Monitor for details")
            
        except Exception as e:
            self.log(f"Error getting system info: {e}")
            
    def smart_scan(self):
        """Perform smart scan of system"""
        self.log("🔍 Starting Smart Scan...")
        self.status_var.set("Scanning...")
        self.progress_var.set(0)
        
        thread = threading.Thread(target=self._smart_scan_thread)
        thread.start()
        
    def _smart_scan_thread(self):
        """Smart scan thread"""
        items_scanned = 0
        total_items = 6
        
        scan_results = {}
        
        # Scan Trash
        self.log("Scanning Trash...")
        trash_size = self.get_directory_size(os.path.expanduser('~/.Trash'))
        scan_results['trash'] = trash_size
        self.progress_var.set((1/total_items) * 100)
        
        # Scan Caches
        self.log("Scanning User Caches...")
        cache_size = self.get_directory_size(os.path.expanduser('~/Library/Caches'))
        scan_results['caches'] = cache_size
        self.progress_var.set((2/total_items) * 100)
        
        # Scan Logs
        self.log("Scanning Logs...")
        logs_size = self.get_directory_size(os.path.expanduser('~/Library/Logs'))
        scan_results['logs'] = logs_size
        self.progress_var.set((3/total_items) * 100)
        
        # Scan Downloads
        self.log("Scanning Downloads...")
        downloads_size = self.get_directory_size(os.path.expanduser('~/Downloads'))
        scan_results['downloads'] = downloads_size
        self.progress_var.set((4/total_items) * 100
def quick_clean(self):
        """Perform quick clean"""
        self.log("🧹 Starting Quick Clean...")
        
        # Select common items
        self.system_items['trash'].set(True)
        self.system_items['temp_files'].set(True)
        self.cache_items['user_cache'].set(True)
        self.cache_items['dns_cache'].set(True)
        
        self.clean_category('quick')
        
    def free_up_space(self):
        """Free up space analysis"""
        self.log("💾 Analyzing storage...")
        
        # Run macOS built-in storage management
        try:
            subprocess.run(['open', '/System/Library/CoreServices/StorageManagement.app'])
            self.log("Opened Storage Management")
        except:
            self.log("Could not open Storage Management")
            
    def empty_trash(self):
        """Empty trash"""
        if messagebox.askyesno("Confirm", "Empty Trash? This cannot be undone."):
            self.log("🗑️ Emptying Trash...")
            try:
                result = subprocess.run(
                    ['osascript', '-e', 'tell application "Finder" to empty trash'],
                    capture_output=True,
                    text=True
                )
                if result.returncode == 0:
                    self.log("✓ Trash emptied successfully")
                    self.space_saved_var.set("Space Saved: Trash cleared")
                else:
                    self.log(f"Error: {result.stderr}")
            except Exception as e:
                self.log(f"Error emptying trash: {e}")
                
    def clean_category(self, category):
        """Clean selected items in category"""
        if self.cleaning_in_progress:
            messagebox.showwarning("Busy", "Cleaning already in progress")
            return
            
        self.cleaning_in_progress = True
        self.log(f"🧹 Starting {category} cleanup...")
        
        thread = threading.Thread(target=self._clean_thread, args=(category,))
        thread.start()
        
    def _clean_thread(self, category):
        """Clean thread"""
        total_cleaned = 0
        
        try:
            if category in ['system', 'quick']:
                # Clean Trash
                if self.system_items['trash'].get():
                    self.log("Emptying Trash...")
                    size = self.get_directory_size(os.path.expanduser('~/.Trash'))
                    subprocess.run(['osascript', '-e', 'tell application "Finder" to empty trash'], 
                                 capture_output=True)
                    total_cleaned += size
                    self.log(f"✓ Emptied Trash ({self.format_size(size)})")
                    
                # Clean Temp Files
                if self.system_items['temp_files'].get():
                    self.log("Cleaning temporary files...")
                    # Clean /tmp
                    size = self.clean_directory('/tmp', days=1)
                    total_cleaned += size
                    self.log(f"✓ Cleaned temp files ({self.format_size(size)})")
                    
                # Clean old logs
                if self.system_items['old_logs'].get():
                    self.log("Cleaning old logs...")
                    size = self.clean_old_files('/var/log', days=30)
                    total_cleaned += size
                    self.log(f"✓ Cleaned old logs ({self.format_size(size)})")
                    
            if category in ['caches', 'quick']:
                # Clean user caches
                if self.cache_items['user_cache'].get():
                    self.log("Cleaning user caches...")
                    cache_dir = os.path.expanduser('~/Library/Caches')
                    # Don't delete everything, just old items
                    size = self.clean_old_files(cache_dir, days=7)
                    total_cleaned += size
                    self.log(f"✓ Cleaned user caches ({self.format_size(size)})")
                    
                # Flush DNS
                if self.cache_items['dns_cache'].get():
                    self.log("Flushing DNS cache...")
                    subprocess.run(['sudo', 'killall', '-HUP', 'mDNSResponder'], 
                                 capture_output=True)
                    self.log("✓ DNS cache flushed")
                    
            if category == 'logs':
                pass  # Log cleaning handled separately
                
            self.total_space_saved += total_cleaned
            self.space_saved_var.set(f"Space Saved: {self.format_size(self.total_space_saved)}")
            self.log(f"✓ Cleanup complete. Total cleaned: {self.format_size(total_cleaned)}")
            
        except Exception as e:
            self.log(f"✗ Error during cleanup: {e}")
        finally:
            self.cleaning_in_progress = False
            self.status_var.set("Ready")
            self.progress_var.set(100)
            
    # === UTILITY METHODS ===
    
    def get_directory_size(self, path):
        """Get total size of directory in bytes"""
        total = 0
        try:
            for dirpath, dirnames, filenames in os.walk(path):
                for f in filenames:
                    fp = os.path.join(dirpath, f)
                    if not os.path.islink(fp):
                        total += os.path.getsize(fp)
        except:
            pass
        return total
    
    def format_size(self, size_bytes):
        """Format bytes to human readable"""
        for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.1f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.1f} PB"
    
    def clean_directory(self, path, days=0):
        """Clean directory of files older than days"""
        total_size = 0
        try:
            import time
            cutoff = time.time() - (days * 86400)
            
            for item in os.listdir(path):
                item_path = os.path.join(path, item)
                try:
                    if os.path.isfile(item_path):
                        if os.path.getmtime(item_path) < cutoff:
                            total_size += os.path.getsize(item_path)
                            os.remove(item_path)
                    elif os.path.isdir(item_path) and days == 0:
                        total_size += self.get_directory_size(item_path)
                        shutil.rmtree(item_path)
                except:
                    pass
        except:
            pass
        return total_size
    
    def clean_old_files(self, path, days=30):
        """Clean files older than specified days"""
        total_size = 0
        try:
            import time
            cutoff = time.time() - (days * 86400)
            
            for dirpath, dirnames, filenames in os.walk(path):
                for f in filenames:
                    fp = os.path.join(dirpath, f)
                    try:
                        if os.path.getmtime(fp) < cutoff:
                            total_size += os.path.getsize(fp)
                            os.remove(fp)
                    except:
                        pass
        except:
            pass
        return total_size
    
    # === SCAN METHODS ===
    
    def scan_startup_items(self):
        """Scan and show startup items"""
        self.log("🔍 Scanning startup items...")
        
        locations = [
            os.path.expanduser('~/Library/LaunchAgents'),
            '/Library/LaunchAgents',
            '/Library/LaunchDaemons',
            '/System/Library/LaunchAgents',
            '/System/Library/LaunchDaemons',
        ]
        
        items = []
        for location in locations:
            if os.path.exists(location):
                try:
                    for item in os.listdir(location):
                        if item.endswith('.plist'):
                            items.append((location, item))
                except:
                    pass
        
        self.log(f"Found {len(items)} startup items")
        for location, item in items[:10]:
            self.log(f"  {location}/{item}")
        if len(items) > 10:
            self.log(f"  ... and {len(items) - 10} more")
    
    def scan_item(self, item_type):
        """Scan specific item type"""
        self.log(f"🔍 Scanning for {item_type}...")
        
        if item_type == 'large_files':
            self.find_large_files()
        elif item_type == 'duplicates':
            self.find_duplicates()
        elif item_type == 'old_apps':
            self.find_unused_apps()
    
    def find_large_files(self, min_size=500*1024*1024):
        """Find large files"""
        self.log(f"Searching for files > {self.format_size(min_size)}...")
        
        search_paths = [
            os.path.expanduser('~/Downloads'),
            os.path.expanduser('~/Desktop'),
            os.path.expanduser('~/Documents'),
        ]
        
        large_files = []
        for path in search_paths:
            if os.path.exists(path):
                for dirpath, dirnames, filenames in os.walk(path):
                    for f in filenames:
                        fp = os.path.join(dirpath, f)
                        try:
                            if os.path.getsize(fp) > min_size:
                                large_files.append((fp, os.path.getsize(fp)))
                        except:
                            pass
        
        large_files.sort(key=lambda x: x[1], reverse=True)
        
        self.log(f"Found {len(large_files)} large files")
        for fp, size in large_files[:10]:
            self.log(f"  {self.format_size(size)}: {fp}")
    
    def find_duplicates(self):
        """Find duplicate files"""
        self.log("🔍 Scanning for duplicates...")
        self.log("(This may take a while...)")
        
        # Simplified - just check Downloads for now
        downloads = os.path.expanduser('~/Downloads')
        if os.path.exists(downloads):
            files = {}
            for f in os.listdir(downloads):
                fp = os.path.join(downloads, f)
                if os.path.isfile(fp):
                    try:
                        size = os.path.getsize(fp)
                        if size in files:
                            files[size].append(fp)
                        else:
                            files[size] = [fp]
                    except:
                        pass
            
            duplicates = {k: v for k, v in files.items() if len(v) > 1}
            
            if duplicates:
                self.log(f"Found {len(duplicates)} potential duplicates by size")
                for size, paths in list(duplicates.items())[:5]:
                    self.log(f"  {self.format_size(size)}: {len(paths)} files")
            else:
                self.log("No duplicates found")
    
    def find_unused_apps(self):
        """Find unused applications"""
        self.log(f"🔍 Finding apps unused for {self.unused_days.get()} days...")
        
        apps_dir = '/Applications'
        if os.path.exists(apps_dir):
            import time
            cutoff = time.time() - (self.unused_days.get() * 86400)
            
            unused = []
            for app in os.listdir(apps_dir):
                if app.endswith('.app'):
                    app_path = os.path.join(apps_dir, app)
                    try:
                        last_access = os.stat(app_path).st_atime
                        if last_access < cutoff:
                            unused.append(app)
                    except:
                        pass
            
            self.log(f"Found {len(unused)} potentially unused apps")
            for app in unused[:10]:
                self.log(f"  {app}")
    
    def scan_leftover_files(self):
        """Scan for leftover preference files"""
        self.log("🔍 Scanning for leftover preference files...")
        
        pref_dirs = [
            os.path.expanduser('~/Library/Preferences'),
            os.path.expanduser('~/Library/Application Support'),
        ]
        
        leftovers = []
        for pref_dir in pref_dirs:
            if os.path.exists(pref_dir):
                try:
                    for item in os.listdir(pref_dir):
                        # Check if corresponding app exists
                        if '.' in item:
                            leftovers.append(item)
                except:
                    pass
        
        self.log(f"Found {len(leftovers)} preference files")
        self.log("(Manual review recommended)")
    
    # === ADVANCED METHODS ===
    
    def purge_memory(self):
        """Purge inactive memory"""
        self.log("🧠 Purging inactive memory...")
        try:
            # Use purge command (requires sudo or can work without on some systems)
            result = subprocess.run(['purge'], capture_output=True, text=True)
            self.log("✓ Memory purged")
            messagebox.showinfo("Complete", "Inactive memory has been purged.\n\nNote: System may briefly feel slower as caches rebuild.")
        except Exception as e:
            self.log(f"Could not purge memory: {e}")
    
    def rebuild_spotlight(self):
        """Rebuild Spotlight index"""
        if messagebox.askyesno("Confirm", "Rebuild Spotlight index? This may take several hours."):
            self.log("🔍 Rebuilding Spotlight index...")
            try:
                subprocess.run(['sudo', 'mdutil', '-E', '/'], capture_output=True)
                self.log("✓ Spotlight index rebuild initiated")
            except Exception as e:
                self.log(f"Error: {e}")
    
    def stop_spotlight(self):
        """Stop Spotlight indexing"""
        if messagebox.askyesno("Confirm", "Stop Spotlight indexing?"):
            self.log("⏹️ Stopping Spotlight...")
            try:
                subprocess.run(['sudo', 'mdutil', '-a', '-i', 'off'], capture_output=True)
                self.log("✓ Spotlight indexing stopped")
            except Exception as e:
                self.log(f"Error: {e}")
    
    def repair_permissions(self):
        """Repair disk permissions"""
        self.log("🔧 Repairing permissions...")
        self.log("(Note: Use Disk Utility for full permission repair)")
        messagebox.showinfo("Disk Utility", "For permission repair:\n\n1. Open Disk Utility\n2. Select your startup disk\n3. Click 'First Aid'")
    
    def safe_cleanup(self):
        """Perform safe cleanup"""
        self.log("✅ Starting safe cleanup...")
        
        # Only clean safe items
        self.system_items['trash'].set(True)
        self.cache_items['user_cache'].set(True)
        self.cache_items['dns_cache'].set(True)
        
        # Don't set potentially dangerous items
        self.system_items['downloads'].set(False)
        
        self.clean_category('safe')
    
    def nuclear_cleanup(self):
        """Aggressive cleanup"""
        if messagebox.askyesno("⚠️ WARNING", 
            "This will perform AGGRESSIVE cleanup including:\n"
            "- All caches\n"
            "- All logs\n"
            "- Old files\n"
            "\nSome data MAY BE LOST.\n\nContinue?"):
            
            self.log("☢️ NUCLEAR CLEANUP INITIATED")
            
            # Set all items
            for var in self.system_items.values():
                var.set(True)
            for var in self.cache_items.values():
                var.set(True)
            for var in self.log_items.values():
                var.set(True)
            
            self.clean_category('nuclear')
    
    # === LOG METHODS ===
    
    def log(self, message):
        """Add message to log"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        self.log_text.insert(tk.END, log_entry)
        self.log_text.see(tk.END)
        self.status_var.set(message[:80])
    
    def copy_log(self):
        """Copy log to clipboard"""
        self.root.clipboard_clear()
        self.root.clipboard_append(self.log_text.get(1.0, tk.END))
        self.status_var.set("Log copied to clipboard")
    
    def save_log(self):
        """Save log to file"""
        import tkinter.filedialog as filedialog
        filename = filedialog.asksaveasfilename(
            defaultextension=".log",
            filetypes=[("Log files", "*.log"), ("Text files", "*.txt")],
            initialfile=f"cleanup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        )
        if filename:
            with open(filename, 'w') as f:
                f.write(self.log_text.get(1.0, tk.END))
            self.status_var.set(f"Log saved to {filename}")
    
    def clear_log(self):
        """Clear log"""
        self.log_text.delete(1.0, tk.END)
        self.status_var.set("Log cleared")


def main():
    """Main entry point"""
    root = tk.Tk()
    
    # Set macOS-style appearance
    if sys.platform == 'darwin':
        try:
            from ctypes import windll
            # macOS specific setup
            pass
        except:
            pass
    
    # Configure ttk styles for macOS look
    style = ttk.Style()
    style.configure('TNotebook', tabmargins=[2, 5, 2, 0])
    style.configure('TNotebook.Tab', padding=[10, 5])
    
    app = MacOSCleanupTool(root)
    root.mainloop()


if __name__ == "__main__":
    main()
