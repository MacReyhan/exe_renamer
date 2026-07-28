"""
EXE Renamer Manager - GUI Application
Manages Brave, VSCodium, and Helium browser EXE files.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import os
import subprocess
import sys
from pathlib import Path

# =========================================
# Configuration
# =========================================

class Config:
    # Brave Browser
    BRAVE_DIR = Path(os.path.expandvars("C:/Users/mbgaming/AppData/Local/BraveSoftware/Brave-Browser/Application"))
    BRAVE_SOURCE = "brave.exe"
    BRAVE_CHROME = "chrome.exe"
    BRAVE_EDGE = "msedge.exe"
    
    # VSCodium
    VSCODIUM_DIR = Path("C:/Program Files/VSCodium")
    VSCODIUM_SOURCE = "VSCodium.exe"
    VSCODIUM_CHROME = "chrome.exe"
    VSCODIUM_EDGE = "msedge.exe"
    
    # Helium
    HELIUM_DIR = Path(os.path.expandvars("C:/Users/mbgaming/AppData/Local/imput/Helium/Application"))
    HELIUM_SOURCE = "helium.exe"
    HELIUM_CHROME = "chrome.exe"
    HELIUM_EDGE = "msedge.exe"


# =========================================
# EXE Manager Class
# =========================================

class ExeManager:
    """Manages EXE file detection and renaming operations."""
    
    @staticmethod
    def file_exists(path: Path) -> bool:
        """Check if a file exists."""
        return path.exists()
    
    @staticmethod
    def get_current_exe(dir_path: Path) -> str:
        """Get which EXE currently exists in the directory."""
        if not dir_path.exists():
            return "DIR_MISSING"
        
        for exe in ["brave.exe", "VSCodium.exe", "helium.exe", "chrome.exe", "msedge.exe"]:
            if (dir_path / exe).exists():
                return exe
        return "NONE"
    
    @staticmethod
    def get_all_exes(dir_path: Path) -> list:
        """Get list of all EXE files in directory."""
        if not dir_path.exists():
            return []
        return [f.name for f in dir_path.glob("*.exe")]
    
    @staticmethod
    def rename_file(source: Path, target_name: str) -> tuple:
        """
        Rename a file. Returns (success, message).
        If target exists, deletes it first.
        """
        try:
            target = source.parent / target_name
            
            # Check source exists
            if not source.exists():
                return False, f"Source file not found: {source.name}"
            
            # Check if already named correctly
            if source.name == target_name:
                return False, f"File is already named: {target_name}"
            
            # Delete target if exists
            if target.exists():
                target.unlink()
            
            # Perform rename
            source.rename(target)
            return True, f"Renamed {source.name} → {target_name}"
            
        except PermissionError:
            return False, "Permission denied. Run as administrator."
        except Exception as e:
            return False, f"Error: {str(e)}"


# =========================================
# Browser Column Widget
# =========================================

class BrowserColumn(tk.Frame):
    """Represents one browser's column in the GUI."""
    
    def __init__(self, parent, name, dir_path, source_exe, chrome_exe, edge_exe, **kwargs):
        super().__init__(parent, **kwargs)
        self.name = name
        self.dir_path = dir_path
        self.source_exe = source_exe
        self.chrome_exe = chrome_exe
        self.edge_exe = edge_exe
        
        self.exe_manager = ExeManager()
        self.status_labels = {}
        self.buttons = {}
        
        self.build_ui()
    
    def build_ui(self):
        """Build the column UI."""
        # Title
        title_frame = tk.Frame(self, bg="#2d2d2d")
        title_frame.pack(fill=tk.X, padx=5, pady=5)
        
        title_label = tk.Label(
            title_frame,
            text=self.name,
            font=("Segoe UI", 14, "bold"),
            fg="white",
            bg="#2d2d2d"
        )
        title_label.pack(pady=10)
        
        # Directory path
        path_label = tk.Label(
            title_frame,
            text=str(self.dir_path),
            font=("Consolas", 8),
            fg="#888888",
            bg="#2d2d2d",
            wraplength=250
        )
        path_label.pack(pady=(0, 10))
        
        # Status section
        status_frame = tk.Frame(self, bg="#404040")
        status_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Status for each possible EXE
        self.create_status_row(status_frame, self.source_exe)
        self.create_status_row(status_frame, self.chrome_exe)
        self.create_status_row(status_frame, self.edge_exe)
        
        # Current state label
        self.current_label = tk.Label(
            self,
            text="Current: Checking...",
            font=("Segoe UI", 10),
            fg="#aaaaaa",
            bg="#383838"
        )
        self.current_label.pack(pady=10, fill=tk.X, padx=10)
        
        # Buttons section
        buttons_frame = tk.Frame(self, bg="#383838")
        buttons_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Rename buttons
        self.create_rename_button(
            buttons_frame,
            f"Rename to {self.source_exe}",
            self.source_exe
        )
        self.create_rename_button(
            buttons_frame,
            f"Rename to {self.chrome_exe}",
            self.chrome_exe
        )
        self.create_rename_button(
            buttons_frame,
            f"Rename to {self.edge_exe}",
            self.edge_exe
        )
        
        # Refresh button
        refresh_btn = tk.Button(
            buttons_frame,
            text="🔄 Refresh",
            command=self.refresh,
            font=("Segoe UI", 10),
            bg="#555555",
            fg="white",
            activebackground="#666666",
            activeforeground="white",
            relief=tk.FLAT,
            padx=20,
            pady=8
        )
        refresh_btn.pack(pady=(15, 5), fill=tk.X)
    
    def create_status_row(self, parent, exe_name):
        """Create a status row for an EXE file."""
        row_frame = tk.Frame(parent, bg="#404040")
        row_frame.pack(fill=tk.X, pady=2)
        
        status_indicator = tk.Label(
            row_frame,
            text="●",
            font=("Segoe UI", 12),
            fg="#666666",
            bg="#404040",
            width=3
        )
        status_indicator.pack(side=tk.LEFT)
        
        name_label = tk.Label(
            row_frame,
            text=exe_name,
            font=("Segoe UI", 10),
            fg="white",
            bg="#404040"
        )
        name_label.pack(side=tk.LEFT)
        
        self.status_labels[exe_name] = status_indicator
    
    def create_rename_button(self, parent, text, exe_name):
        """Create a rename button."""
        btn = tk.Button(
            parent,
            text=text,
            command=lambda: self.rename_to(exe_name),
            font=("Segoe UI", 10),
            bg="#4a90d9",
            fg="white",
            activebackground="#5da0e9",
            activeforeground="white",
            relief=tk.FLAT,
            padx=10,
            pady=8
        )
        btn.pack(pady=3, fill=tk.X)
        self.buttons[exe_name] = btn
    
    def refresh(self):
        """Refresh the status display."""
        dir_exists = self.dir_path.exists()
        all_exes = self.exe_manager.get_all_exes(self.dir_path) if dir_exists else []
        current = self.exe_manager.get_current_exe(self.dir_path)
        
        # Update status indicators
        for exe_name, label in self.status_labels.items():
            if exe_name in all_exes:
                label.config(fg="#4ade80", text="●")  # Green
            else:
                label.config(fg="#666666", text="○")  # Gray
        
        # Update current label
        if not dir_exists:
            self.current_label.config(text="❌ Directory Missing", fg="#f87171")
        elif current == "NONE":
            self.current_label.config(text="⚠ No EXE Found", fg="#fbbf24")
        elif current == "DIR_MISSING":
            self.current_label.config(text="❌ Directory Missing", fg="#f87171")
        else:
            self.current_label.config(text=f"✓ Current: {current}", fg="#4ade80")
        
        # Update button states
        for exe_name, btn in self.buttons.items():
            if current == exe_name:
                btn.config(bg="#22c55e", state="disabled")  # Green, disabled
            else:
                btn.config(bg="#4a90d9", state="normal")
    
    def rename_to(self, target_exe):
        """Rename the current EXE to target."""
        current = self.exe_manager.get_current_exe(self.dir_path)
        
        if current == "NONE":
            messagebox.showwarning("No File", "No EXE file found to rename.")
            return
        
        if current == target_exe:
            messagebox.showinfo("Already Named", f"File is already named {target_exe}")
            return
        
        source_path = self.dir_path / current
        
        # Confirm dialog
        confirm = messagebox.askyesno(
            "Confirm Rename",
            f"Rename {current} → {target_exe}?\n\nDirectory:\n{self.dir_path}"
        )
        
        if confirm:
            success, msg = self.exe_manager.rename_file(source_path, target_exe)
            if success:
                messagebox.showinfo("Success", msg)
                self.refresh()
            else:
                messagebox.showerror("Error", msg)


# =========================================
# Main Application
# =========================================

class ExeRenamerApp:
    """Main application window."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("EXE Renamer Manager")
        self.root.configure(bg="#383838")
        self.root.geometry("900x550")
        
        self.exe_manager = ExeManager()
        
        self.build_ui()
        self.refresh_all()
        
        # Auto-refresh every 2 seconds
        self.auto_refresh()
    
    def build_ui(self):
        """Build the main UI."""
        # Header
        header_frame = tk.Frame(self.root, bg="#2d2d2d")
        header_frame.pack(fill=tk.X)
        
        title = tk.Label(
            header_frame,
            text="🔧 EXE Renamer Manager",
            font=("Segoe UI", 18, "bold"),
            fg="white",
            bg="#2d2d2d",
            pady=15
        )
        title.pack()
        
        subtitle = tk.Label(
            header_frame,
            text="Real-time browser EXE manager for Brave, VSCodium, and Helium",
            font=("Segoe UI", 10),
            fg="#888888",
            bg="#2d2d2d",
            pady=(0, 10)
        )
        subtitle.pack()
        
        # Columns container
        columns_frame = tk.Frame(self.root, bg="#383838")
        columns_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create three columns
        self.brave_column = BrowserColumn(
            columns_frame,
            "🦁 Brave Browser",
            Config.BRAVE_DIR,
            Config.BRAVE_SOURCE,
            Config.BRAVE_CHROME,
            Config.BRAVE_EDGE
        )
        self.brave_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.vscodium_column = BrowserColumn(
            columns_frame,
            "🔷 VSCodium",
            Config.VSCODIUM_DIR,
            Config.VSCODIUM_SOURCE,
            Config.VSCODIUM_CHROME,
            Config.VSCODIUM_EDGE
        )
        self.vscodium_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        self.helium_column = BrowserColumn(
            columns_frame,
            "💨 Helium",
            Config.HELIUM_DIR,
            Config.HELIUM_SOURCE,
            Config.HELIUM_CHROME,
            Config.HELIUM_EDGE
        )
        self.helium_column.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Footer with refresh all button
        footer_frame = tk.Frame(self.root, bg="#2d2d2d")
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM)
        
        refresh_all_btn = tk.Button(
            footer_frame,
            text="🔄 Refresh All",
            command=self.refresh_all,
            font=("Segoe UI", 11),
            bg="#555555",
            fg="white",
            activebackground="#666666",
            activeforeground="white",
            relief=tk.FLAT,
            padx=30,
            pady=10
        )
        refresh_all_btn.pack(pady=10)
    
    def refresh_all(self):
        """Refresh all columns."""
        self.brave_column.refresh()
        self.vscodium_column.refresh()
        self.helium_column.refresh()
    
    def auto_refresh(self):
        """Auto-refresh status every 2 seconds."""
        self.refresh_all()
        self.root.after(2000, self.auto_refresh)


# =========================================
# Entry Point
# =========================================

def main():
    """Main entry point."""
    root = tk.Tk()
    
    # Set dark theme colors
    root.tk_setPalette(background='#383838', foreground='white',
                       activeBackground='#4a90d9', activeForeground='white')
    
    app = ExeRenamerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
