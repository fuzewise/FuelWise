from tkinter import ttk


class ThemeManager:
    THEMES = {
        "light": {
            "bg_main": "#f0f4f8",
            "bg_card": "#ffffff",
            "bg_header": "#1e3a8a",
            "fg_header": "#ffffff",
            "fg_text": "#1e293b",
            "fg_muted": "#64748b",
            "input_bg": "#ffffff",
            "input_fg": "#0f172a",
            "box_bg": "#eff6ff",
            "box_fg": "#1e40af",
            "btn_primary": "#2563eb",
            "btn_secondary": "#64748b",
            "btn_danger": "#dc2626",
            "tree_bg": "#ffffff",
            "tree_fg": "#1e293b",
            "tree_heading_bg": "#e2e8f0",
            "tree_heading_fg": "#0f172a",
            "chart_bg": "#ffffff",
            "chart_fg": "#1e293b",
        },
        "dark": {
            "bg_main": "#0f172a",
            "bg_card": "#1e293b",
            "bg_header": "#020617",
            "fg_header": "#f8fafc",
            "fg_text": "#f1f5f9",
            "fg_muted": "#94a3b8",
            "input_bg": "#334155",
            "input_fg": "#f8fafc",
            "box_bg": "#172554",
            "box_fg": "#93c5fd",
            "btn_primary": "#3b82f6",
            "btn_secondary": "#475569",
            "btn_danger": "#ef4444",
            "tree_bg": "#1e293b",
            "tree_fg": "#f1f5f9",
            "tree_heading_bg": "#334155",
            "tree_heading_fg": "#f8fafc",
            "chart_bg": "#1e293b",
            "chart_fg": "#f1f5f9",
        },
    }

    def __init__(self):
        self.current = "light"

    def toggle(self):
        self.current = "dark" if self.current == "light" else "light"
        return self.current

    def get(self):
        return self.THEMES[self.current]

    def apply_ttk_styles(self):
        t = self.get()
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TNotebook", background=t["bg_main"], borderwidth=0)
        style.configure(
            "TNotebook.Tab",
            background=t["tree_heading_bg"],
            foreground=t["fg_text"],
            padding=[12, 6],
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", t["bg_card"])],
            foreground=[("selected", t["btn_primary"])],
        )

        style.configure(
            "Treeview",
            background=t["tree_bg"],
            foreground=t["tree_fg"],
            fieldbackground=t["tree_bg"],
            rowheight=26,
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background=t["tree_heading_bg"],
            foreground=t["tree_heading_fg"],
            font=("Segoe UI", 9, "bold"),
        )
