from tkinter import Frame, Label, Entry, Button, END
import os
import ctypes
import sys

def resource_path(relative):
        if hasattr(sys, "_MEIPASS"):
            return os.path.join(sys._MEIPASS, relative)
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), relative)

class BasePage(Frame):
    def __init__(self, parent):
        super().__init__(parent, bg="LightBlue")

        self.load_app_fonts()

        # ===== FONT SYSTEM =====
        self.FONT_TITLE = ("TH Sarabun PSK", 35, "bold") if os.name=="nt" else ("Arial", 28, "bold")
        self.FONT_MAIN  = ("TH Sarabun PSK", 25, "bold") if os.name=="nt" else ("Arial", 16)
        self.FONT_SMALL = ("TH Sarabun PSK", 18, "bold") if os.name=="nt" else ("Arial", 12)


        self.setup_treeview_style()


        # ===== state =====
        self.user = ""
        self.role = "user"

        # ===== theme =====
        self.bg_main = "LightBlue"
        self.bg_bar = "#dfefff"
        self.font_main = ("Segoe UI", 11)
        self.primary = "#2196F3"
        self.success = "#4CAF50"
        self.warning = "#FFC107"
        self.danger = "#F44336"
        self.gray = "#7C7171"
        self.black = "#312828"

        # ===== LAYOUT ROOT =====
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=0)  # user bar ไม่ยืด
        self.grid_rowconfigure(1, weight=1)  # body ยืด
        self.grid_rowconfigure(2, weight=0)  # bottom bar ไม่ยืด  

        # ================= TOP USER BAR =================
        self.user_bar = Frame(self, bg=self.bg_bar, height=40)
        self.user_bar.grid(row=0, column=0, sticky="ew")
        self.user_bar.grid_columnconfigure(1, weight=1)

        self.lbl_user = None
        self.lbl_role = None
        self._build_user_bar()

        # ================= BODY (ของใหม่) =================
        self.body = Frame(self, bg=self.bg_main)
        self.body.grid(row=1, column=0, sticky="nsew")
        self.body.grid_columnconfigure(0, weight=1)

        # ⚠️ สำคัญ — ทำ alias ให้ของเก่าไม่พัง
        self.content = self.body

        # ================= BOTTOM BAR (ของใหม่) =================
        self.bottom_bar = Frame(self, bg="#e6e6e6", height=45)
        self.bottom_bar.grid(row=2, column=0, sticky="ew")
        self.bottom_bar.grid_columnconfigure(0, weight=1)

    # ================= User Bar =================
    
    
    def _build_user_bar(self):
        Label(self.user_bar, text="ผู้ใช้:", bg=self.bg_bar, font=("Arial", 20, "bold")).grid(row=0, column=0, padx=5, sticky="w")

        self.lbl_user = Label(self.user_bar, text="-", bg=self.bg_bar, font=("Arial", 20, "bold"))
        self.lbl_user.grid(row=0, column=1, sticky="w")

        self.lbl_role = Label(self.user_bar, text="user", bg=self.bg_bar, font=("Arial", 20, "bold"))
        self.lbl_role.grid(row=0, column=2, sticky="e", padx=10)

    # ================= Lifecycle =================
    def set_user(self, user):
        self.user = user
        self.lbl_user.config(text=user)

    def set_role(self, role):
        self.role = role
        self.lbl_role.config(text=role)

    def on_show(self):
        pass

    def show(self):
        self.tkraise()
        self.on_show()
        

    # ================= UI Entry =================
    def ui_entry(self, parent, row, column,
                placeholder="", show=None,
                colspan=1, textvariable=None,
                width=None, font=None):

        outer = Frame(parent, bg="#CCCCCC")
        outer.grid(row=row, column=column, columnspan=colspan, sticky="ew", pady=6)

        entry = Entry(
            outer,
            font=font or self.FONT_MAIN,  # ✅ ใช้ font ที่ส่งมา หรือค่า default
            relief="flat",
            bg="white",
            show=show,
            textvariable=textvariable
        )
        if width:
            entry.config(width=width)

        entry.grid(row=0, column=0, sticky="ew", padx=4, pady=4, ipady=6)

        outer.grid_columnconfigure(0, weight=1)

        if placeholder:
            self._add_placeholder(entry, placeholder)

        entry.bind("<FocusIn>", lambda e: outer.config(bg=self.primary), add="+")
        entry.bind("<FocusOut>", lambda e: outer.config(bg="#CCCCCC"), add="+")


        return {"entry": entry, "outer": outer}

    # ================= UI Button =================
    def ui_button(self, parent, text, command, row, column, style="primary", colspan=1):
        styles = {
            "primary": self.primary,
            "success": self.success,
            "warning": self.warning,
            "danger": self.danger,
            "secondary": self.gray,
            "black" : self.black
        }

        btn = Button(parent, text=text, command=command,
                     font=self.FONT_SMALL,
                     bg=styles.get(style, self.primary),
                     fg="white",
                     activebackground=styles.get(style, self.primary),
                     relief="flat", cursor="hand2")

        btn.grid(row=row, column=column, columnspan=colspan,
                 padx=5, pady=10, sticky="ew")

        return btn

    # ================= Placeholder =================
    def _add_placeholder(self, entry, text):
        entry.insert(0, text)
        entry.config(fg="#999999")

        def on_focus_in(e):
            if entry.get() == text:
                entry.delete(0, END)
                entry.config(fg="#333333")

        def on_focus_out(e):
            if entry.get() == "":
                entry.insert(0, text)
                entry.config(fg="#999999")

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)

    def set_entry_error(self, outer):
        outer.config(bg=self.danger)

    def set_entry_normal(self, outer):
        outer.config(bg="#CCCCCC")

    def ui_card(self, parent, row, column, padx=30, pady=30):
        card = Frame(parent, bg="LightBlue", padx=padx, pady=pady)
        card.grid(row=row, column=column, sticky="nsew")
        card.grid_columnconfigure(0, weight=1)
        return card
    def clear_body(self):
        for w in self.body.winfo_children():
            w.destroy()

    # ================= FOOTER API =================
    def clear_footer(self):
        for w in self.bottom_bar.winfo_children():
            w.destroy()


    def add_footer_button(
        self,
        text,
        command,
        column=0,
        style="primary",
        colspan=1,
        sticky="ew"
    ):
        """
        เพิ่มปุ่มใน bottom action bar
        ใช้แทนการสร้างปุ่มตรง ๆ
        """
        btn = Button(
            self.bottom_bar,
            text=text,
            command=command,
            font=("Segoe UI", 14, "bold"),
            bg={
                "primary": self.primary,
                "success": self.success,
                "warning": self.warning,
                "danger": self.danger,
                "secondary": self.gray
            }.get(style, self.primary),
            fg="white",
            activebackground={
                "primary": self.primary,
                "success": self.success,
                "warning": self.warning,
                "danger": self.danger,
                "secondary": self.gray
            }.get(style, self.primary),
            relief="flat",
            cursor="hand2",
            padx=10,
            pady=8
        )

        btn.grid(row=0, column=column, columnspan=colspan, padx=10, pady=5, sticky=sticky)

        self.bottom_bar.grid_columnconfigure(column, weight=1)

        return btn

    def load_app_fonts(self):
        """โหลดฟอนต์จากโฟลเดอร์โปรเจกต์เข้า memory (Windows)"""
        if os.name != "nt":
            return

        FR_PRIVATE = 0x10
        base_dir = os.path.dirname(os.path.abspath(__file__))
        font_dir = resource_path("fonts")


        fonts = [
            "THSarabun.ttf",
            "THSarabun Bold.ttf",
            "THSarabun Italic.ttf",
            "THSarabun BoldItalic.ttf",
        ]

        for f in fonts:
            path = os.path.join(font_dir, f)
            if os.path.exists(path):
                try:
                    ctypes.windll.gdi32.AddFontResourceExW(path, FR_PRIVATE, 0)
                except:
                    pass


    def setup_treeview_style(self):
        try:
            from tkinter import ttk
            style = ttk.Style()
            style.theme_use("default")

            style.configure("Treeview", font=self.FONT_MAIN, rowheight=34)
            style.configure("Treeview.Heading", font=("TH Sarabun PSK", 22, "bold"))
        except:
            pass


    


