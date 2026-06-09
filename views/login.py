import customtkinter as ctk
from tkinter import messagebox
import sqlite3
import os
import hashlib

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class LoginWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Restaurant Management System")
        self.geometry("1200x700")
        self.resizable(False, False)

        self.build_ui()

    def build_ui(self):

        # LEFT PANEL
        self.left_frame = ctk.CTkFrame(
            self,
            width=500,
            corner_radius=0,
            fg_color="#0F172A"
        )

        self.left_frame.pack(
            side="left",
            fill="both"
        )

        title = ctk.CTkLabel(
            self.left_frame,
            text="NHÀ HÀNG XINH",
            font=("Segoe UI", 35, "bold")
        )

        title.place(
            relx=0.5,
            rely=0.25,
            anchor="center"
        )

        subtitle = ctk.CTkLabel(
            self.left_frame,
            text="Restaurant Management System",
            font=("Segoe UI", 18)
        )

        subtitle.place(
            relx=0.5,
            rely=0.33,
            anchor="center"
        )

        icon = ctk.CTkLabel(
            self.left_frame,
            text="🍽️",
            font=("Arial", 90)
        )

        icon.place(
            relx=0.5,
            rely=0.55,
            anchor="center"
        )

        # RIGHT PANEL
        self.right_frame = ctk.CTkFrame(
            self,
            corner_radius=0,
            fg_color="#F8FAFC"
        )

        self.right_frame.pack(
            side="right",
            expand=True,
            fill="both"
        )

        login_title = ctk.CTkLabel(
            self.right_frame,
            text="ĐĂNG NHẬP",
            text_color="#111827",
            font=("Segoe UI", 32, "bold")
        )

        login_title.place(
            relx=0.5,
            rely=0.20,
            anchor="center"
        )

        self.username = ctk.CTkEntry(
            self.right_frame,
            width=320,
            height=50,
            placeholder_text="Tên đăng nhập",
            corner_radius=15
        )

        self.username.place(
            relx=0.5,
            rely=0.35,
            anchor="center"
        )

        self.password = ctk.CTkEntry(
            self.right_frame,
            width=320,
            height=50,
            show="*",
            placeholder_text="Mật khẩu",
            corner_radius=15
        )

        self.password.place(
            relx=0.5,
            rely=0.45,
            anchor="center"
        )

        login_btn = ctk.CTkButton(
            self.right_frame,
            text="Đăng nhập",
            width=320,
            height=50,
            corner_radius=15,
            fg_color="#6D28D9",
            hover_color="#5B21B6",
            command=self.login
        )

        login_btn.place(
            relx=0.5,
            rely=0.58,
            anchor="center"
        )

        exit_btn = ctk.CTkButton(
            self.right_frame,
            text="Thoát",
            width=320,
            height=50,
            corner_radius=15,
            fg_color="#EF4444",
            hover_color="#DC2626",
            command=self.destroy
        )

        exit_btn.place(
            relx=0.5,
            rely=0.68,
            anchor="center"
        )

    def login(self):
        user = self.username.get().strip()
        password = self.password.get()

        if not user or not password:
            messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập tên đăng nhập và mật khẩu.")
            return

        db_path = os.path.join(os.path.dirname(__file__), "..", "database", "restaurant.db")
        db_path = os.path.normpath(db_path)

        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        cursor.execute("SELECT password FROM TAIKHOAN WHERE username=?", (user,))
        row = cursor.fetchone()

        conn.close()

        if row:
            stored_hash = row[0]
            provided_hash = hashlib.sha256(password.encode('utf-8')).hexdigest()
            if stored_hash == provided_hash:
                messagebox.showinfo("Thông báo", "Đăng nhập thành công")
                try:
                    self.destroy()
                    from views.dashboard import Dashboard
                    app = Dashboard()
                    app.mainloop()
                except Exception as e:
                    import traceback
                    traceback.print_exc()
                    messagebox.showerror("Lỗi khi mở Dashboard", str(e))
                return

        messagebox.showerror("Lỗi", "Sai tài khoản hoặc mật khẩu")

if __name__ == "__main__":
    app = LoginWindow()
    app.mainloop()
