import tkinter as tk
from tkinter import ttk, messagebox
import calendar
import csv
import os
from datetime import datetime, date, timedelta
import uuid
 
# ─── SECTION 1: Constants and Theme Definitions ───────────────────────────────
CSV_FILE = os.path.join(os.path.expanduser("~"), "academic_tasks.csv")
CSV_HEADERS = ["id", "title", "subject", "description", "priority", "deadline", "status", "created_at"]
 
BG_DARK    = "#0F1117"
BG_CARD    = "#1A1D27"
BG_INPUT   = "#232635"
ACCENT     = "#6C63FF"
ACCENT2    = "#A78BFA"
TEXT_MAIN  = "#F0F0FF"
TEXT_SUB   = "#8B8FA8"
TEXT_MUTED = "#555870"
SUCCESS    = "#22C55E"
WARNING    = "#F59E0B"
DANGER     = "#EF4444"
OVERDUE    = "#FF2D55"
BORDER     = "#2A2D3E"
 
PRIORITY_COLORS = {"High": DANGER, "Medium": WARNING, "Low": SUCCESS}
 
THEMES = {
    "Dark": {
        "BG_DARK": "#0F1117",
        "BG_CARD": "#1A1D27",
        "BG_INPUT": "#232635",
        "ACCENT": "#6C63FF",
        "ACCENT2": "#A78BFA",
        "TEXT_MAIN": "#F0F0FF",
        "TEXT_SUB": "#8B8FA8",
        "TEXT_MUTED": "#555870",
        "SUCCESS": "#22C55E",
        "WARNING": "#F59E0B",
        "DANGER": "#EF4444",
        "OVERDUE": "#FF2D55",
        "BORDER": "#2A2D3E",
    },
    "Pink": {
        "BG_DARK": "#2D1B2D",
        "BG_CARD": "#4A2A4A",
        "BG_INPUT": "#5A3A5A",
        "ACCENT": "#FF69B4",
        "ACCENT2": "#FFB6C1",
        "TEXT_MAIN": "#FFF0F5",
        "TEXT_SUB": "#DDA0DD",
        "TEXT_MUTED": "#9370DB",
        "SUCCESS": "#32CD32",
        "WARNING": "#FFD700",
        "DANGER": "#DC143C",
        "OVERDUE": "#FF1493",
        "BORDER": "#6A5ACD",
    },
    "Blue": {
        "BG_DARK": "#0F1419",
        "BG_CARD": "#1A2332",
        "BG_INPUT": "#233044",
        "ACCENT": "#1E90FF",
        "ACCENT2": "#87CEEB",
        "TEXT_MAIN": "#F0F8FF",
        "TEXT_SUB": "#B0C4DE",
        "TEXT_MUTED": "#778899",
        "SUCCESS": "#00FF7F",
        "WARNING": "#FFA500",
        "DANGER": "#FF4500",
        "OVERDUE": "#FF6347",
        "BORDER": "#4682B4",
    },
    "White": {
        "BG_DARK": "#FFFFFF",
        "BG_CARD": "#F5F5F5",
        "BG_INPUT": "#E0E0E0",
        "ACCENT": "#000000",
        "ACCENT2": "#333333",
        "TEXT_MAIN": "#000000",
        "TEXT_SUB": "#666666",
        "TEXT_MUTED": "#999999",
        "SUCCESS": "#008000",
        "WARNING": "#FF8C00",
        "DANGER": "#FF0000",
        "OVERDUE": "#DC143C",
        "BORDER": "#CCCCCC",
    },
    "Grey": {
        "BG_DARK": "#2F2F2F",
        "BG_CARD": "#404040",
        "BG_INPUT": "#505050",
        "ACCENT": "#808080",
        "ACCENT2": "#A0A0A0",
        "TEXT_MAIN": "#FFFFFF",
        "TEXT_SUB": "#C0C0C0",
        "TEXT_MUTED": "#909090",
        "SUCCESS": "#90EE90",
        "WARNING": "#FFDAB9",
        "DANGER": "#FFA07A",
        "OVERDUE": "#FF6B6B",
        "BORDER": "#606060",
    },
}