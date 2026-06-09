import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox
import datetime
import os
import sqlite3

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Dashboard(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Dashboard - Restaurant Management")
        self.geometry("1200x700")
        self.resizable(False, False)
        self.build_ui()
        self.update_clock()

    def build_ui(self):
        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0)
        self.sidebar.pack(side="left", fill="y")

        logo = ctk.CTkLabel(self.sidebar, text="🍽️ NHÀ HÀNG", font=("Segoe UI", 16, "bold"))
        logo.pack(pady=20)

        btn_home = ctk.CTkButton(self.sidebar, text="Tổng quan", command=self.show_overview)
        btn_home.pack(fill="x", padx=12, pady=6)
        btn_orders = ctk.CTkButton(self.sidebar, text="Hóa đơn", command=self.show_invoices_page)
        btn_orders.pack(fill="x", padx=12, pady=6)

        btn_menu = ctk.CTkButton(self.sidebar, text="Món ăn", command=self.show_menu_page)
        btn_menu.pack(fill="x", padx=12, pady=6)

        btn_staff = ctk.CTkButton(self.sidebar, text="Nhân sự", command=self.show_staff_page)
        btn_staff.pack(fill="x", padx=12, pady=6)

        # Top area with search and clock
        top_frame = ctk.CTkFrame(self, height=80, corner_radius=0)
        top_frame.pack(side="top", fill="x")

        self.page_title = ctk.CTkLabel(top_frame, text="Bảng điều khiển", font=("Segoe UI", 20, "bold"))
        self.page_title.place(relx=0.02, rely=0.5, anchor="w")

        self.clock_label = ctk.CTkLabel(top_frame, text="")
        self.clock_label.place(relx=0.98, rely=0.5, anchor="e")

        # Main content area
        self.content = ctk.CTkFrame(self, corner_radius=0)
        self.content.pack(expand=True, fill="both", padx=12, pady=(6,12))

        self.show_overview()

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_overview(self):
        self.page_title.configure(text="Tổng quan")
        self.clear_content()

        cards_frame = ctk.CTkFrame(self.content, corner_radius=0, height=120)
        cards_frame.pack(fill="x", pady=6)

        self.card_revenue = ctk.CTkFrame(cards_frame, width=200, height=100, corner_radius=10)
        self.card_revenue.pack(side="left", padx=8, pady=8)
        ctk.CTkLabel(self.card_revenue, text="Doanh thu", font=("Segoe UI", 14, "bold")).pack(pady=6)
        self.revenue_label = ctk.CTkLabel(self.card_revenue, text="₫ 0", font=("Segoe UI", 12))
        self.revenue_label.pack()

        self.card_invoices = ctk.CTkFrame(cards_frame, width=200, height=100, corner_radius=10)
        self.card_invoices.pack(side="left", padx=8, pady=8)
        ctk.CTkLabel(self.card_invoices, text="Hóa đơn", font=("Segoe UI", 14, "bold")).pack(pady=6)
        self.customers_label = ctk.CTkLabel(self.card_invoices, text="0", font=("Segoe UI", 12))
        self.customers_label.pack()

        self.card_dishes = ctk.CTkFrame(cards_frame, width=200, height=100, corner_radius=10)
        self.card_dishes.pack(side="left", padx=8, pady=8)
        ctk.CTkLabel(self.card_dishes, text="Món ăn", font=("Segoe UI", 14, "bold")).pack(pady=6)
        self.dishes_label = ctk.CTkLabel(self.card_dishes, text="0", font=("Segoe UI", 12))
        self.dishes_label.pack()

        bottom_frame = ctk.CTkFrame(self.content)
        bottom_frame.pack(expand=True, fill="both", pady=6)

        chart_frame = ctk.CTkFrame(bottom_frame, width=600, corner_radius=10)
        chart_frame.pack(side="left", expand=True, fill="both", padx=8, pady=8)
        ctk.CTkLabel(chart_frame, text="Biểu đồ doanh thu (mẫu)", font=("Segoe UI", 14, "bold")).pack(pady=6)
        canvas = tk.Canvas(chart_frame, bg="#F8FAFC")
        canvas.pack(expand=True, fill="both", padx=10, pady=10)
        values = [50, 70, 40, 90, 60, 80]
        w = 60
        gap = 20
        for i, v in enumerate(values):
            x0 = 50 + i*(w+gap)
            y0 = 250 - v*2
            x1 = x0 + w
            y1 = 250
            canvas.create_rectangle(x0, y0, x1, y1, fill="#6D28D9")
            canvas.create_text(x0 + w/2, y1 + 12, text=f"T{i+1}")

        right_col = ctk.CTkFrame(bottom_frame, width=320, corner_radius=10)
        right_col.pack(side="right", fill="y", padx=8, pady=8)

        ctk.CTkLabel(right_col, text="Hóa đơn gần nhất", font=("Segoe UI", 14, "bold")).pack(pady=6)
        self.invoices_list = tk.Listbox(right_col, height=8)
        self.invoices_list.pack(fill="both", padx=8, pady=4)

        db_path = os.path.join(os.path.dirname(__file__), '..', 'database', 'restaurant.db')
        db_path = os.path.normpath(db_path)
        try:
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            cur.execute('SELECT id, total, created_at FROM INVOICE ORDER BY id DESC LIMIT 10')
            rows = cur.fetchall()
            for r in rows:
                self.invoices_list.insert('end', f"HD{r[0]:03d} - ₫{int(r[1])} - {r[2]}")
            cur.execute('SELECT SUM(total) FROM INVOICE')
            s = cur.fetchone()[0] or 0
            self.revenue_label.configure(text=f'₫ {int(s):,}')
            cur.execute('SELECT COUNT(*) FROM INVOICE')
            c = cur.fetchone()[0] or 0
            self.customers_label.configure(text=str(c))
            cur.execute('SELECT COUNT(*) FROM MENU')
            m = cur.fetchone()[0] or 0
            self.dishes_label.configure(text=str(m))
            conn.close()
        except Exception:
            pass

    def show_invoices_page(self):
        self.page_title.configure(text="Hóa đơn")
        self.clear_content()

        header = ctk.CTkFrame(self.content, height=90)
        header.pack(fill='x')
        ctk.CTkLabel(header, text='Quản lý Hóa đơn', font=('Segoe UI', 28, 'bold')).pack(side='left', padx=24)

        stats_frame = ctk.CTkFrame(self.content, corner_radius=20)
        stats_frame.pack(fill='x', padx=20, pady=12)
        ctk.CTkLabel(stats_frame, text='Tổng doanh thu', font=('Segoe UI', 14, 'bold')).grid(row=0, column=0, sticky='w', padx=16, pady=12)
        ctk.CTkLabel(stats_frame, text='Số hóa đơn', font=('Segoe UI', 14, 'bold')).grid(row=0, column=1, sticky='w', padx=16, pady=12)
        ctk.CTkLabel(stats_frame, text='Hóa đơn mới nhất', font=('Segoe UI', 14, 'bold')).grid(row=0, column=2, sticky='w', padx=16, pady=12)

        total_label = ctk.CTkLabel(stats_frame, text='₫ 0', font=('Segoe UI', 20, 'bold'))
        total_label.grid(row=1, column=0, padx=16, pady=8, sticky='w')
        count_label = ctk.CTkLabel(stats_frame, text='0', font=('Segoe UI', 20, 'bold'))
        count_label.grid(row=1, column=1, padx=16, pady=8, sticky='w')
        latest_label = ctk.CTkLabel(stats_frame, text='Chưa có', font=('Segoe UI', 20, 'bold'))
        latest_label.grid(row=1, column=2, padx=16, pady=8, sticky='w')

        control_frame = ctk.CTkFrame(self.content)
        control_frame.pack(fill='x', padx=20, pady=6)
        ctk.CTkLabel(control_frame, text='Tìm kiếm:', font=('Segoe UI', 14)).pack(side='left', padx=(8,6))
        filtro = ctk.CTkEntry(control_frame, placeholder_text='ID hoặc ngày', width=260)
        filtro.pack(side='left', padx=(0,12))
        ctk.CTkButton(control_frame, text='Lọc', command=lambda: populate_tree()).pack(side='left')
        ctk.CTkButton(control_frame, text='Tải lại', fg_color='#6D28D9', command=lambda: populate_tree()).pack(side='left', padx=10)

        tree_frame = ctk.CTkFrame(self.content)
        tree_frame.pack(expand=True, fill='both', padx=20, pady=12)
        tree = ttk.Treeview(tree_frame, columns=('id', 'total', 'created'), show='headings', selectmode='browse')
        tree.heading('id', text='ID')
        tree.heading('total', text='Tổng')
        tree.heading('created', text='Ngày tạo')
        tree.column('id', width=120, anchor='center')
        tree.column('total', width=180, anchor='center')
        tree.column('created', width=260, anchor='center')
        tree.pack(expand=True, fill='both', side='left', padx=(8,0), pady=8)

        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=tree.yview)
        scrollbar.pack(fill='y', side='right', padx=(0,8), pady=8)
        tree.configure(yscrollcommand=scrollbar.set)

        action_frame = ctk.CTkFrame(self.content)
        action_frame.pack(fill='x', padx=20, pady=(0,20))
        ctk.CTkButton(action_frame, text='Xem chi tiết', fg_color='#6D28D9', command=lambda: view_selected()).pack(side='left', padx=6)
        ctk.CTkButton(action_frame, text='Xóa', fg_color='#EF4444', hover_color='#DC2626', command=lambda: delete_selected()).pack(side='left', padx=6)

        db_path = os.path.join(os.path.dirname(__file__), '..', 'database', 'restaurant.db')
        db_path = os.path.normpath(db_path)

        def populate_tree():
            for i in tree.get_children():
                tree.delete(i)
            q = filtro.get().strip()
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            if q:
                cur.execute("SELECT id, total, created_at FROM INVOICE WHERE id=? OR created_at LIKE ? ORDER BY id DESC", (q, f'%{q}%'))
            else:
                cur.execute('SELECT id, total, created_at FROM INVOICE ORDER BY id DESC')
            rows = cur.fetchall()
            for r in rows:
                tree.insert('', 'end', values=(r[0], f'₫{int(r[1]):,}', r[2]))
            if rows:
                total_label.configure(text=f'₫{int(sum(r[1] for r in rows)):,}')
                count_label.configure(text=str(len(rows)))
                latest_label.configure(text=rows[0][2])
            conn.close()

        def view_selected():
            sel = tree.selection()
            if not sel:
                return
            vals = tree.item(sel[0])['values']
            messagebox.showinfo('Chi tiết hóa đơn', f'ID: {vals[0]}\nTổng: {vals[1]}\nNgày tạo: {vals[2]}')

        def delete_selected():
            sel = tree.selection()
            if not sel:
                return
            vals = tree.item(sel[0])['values']
            if messagebox.askyesno('Xác nhận', f'Xóa hóa đơn HD{vals[0]:03d}?'):
                conn = sqlite3.connect(db_path)
                cur = conn.cursor()
                cur.execute('DELETE FROM INVOICE WHERE id=?', (vals[0],))
                conn.commit()
                conn.close()
                populate_tree()

        populate_tree()

    def show_menu_page(self):
        self.page_title.configure(text="Món ăn")
        self.clear_content()

        header = ctk.CTkFrame(self.content, height=90)
        header.pack(fill='x')
        ctk.CTkLabel(header, text='Quản lý Món ăn', font=('Segoe UI', 28, 'bold')).pack(side='left', padx=24)

        stats_frame = ctk.CTkFrame(self.content, corner_radius=20)
        stats_frame.pack(fill='x', padx=20, pady=12)
        ctk.CTkLabel(stats_frame, text='Tổng loại món', font=('Segoe UI', 14, 'bold')).grid(row=0, column=0, sticky='w', padx=16, pady=12)
        ctk.CTkLabel(stats_frame, text='Giá trung bình', font=('Segoe UI', 14, 'bold')).grid(row=0, column=1, sticky='w', padx=16, pady=12)

        count_label = ctk.CTkLabel(stats_frame, text='0', font=('Segoe UI', 20, 'bold'))
        count_label.grid(row=1, column=0, padx=16, pady=8, sticky='w')
        avg_label = ctk.CTkLabel(stats_frame, text='₫ 0', font=('Segoe UI', 20, 'bold'))
        avg_label.grid(row=1, column=1, padx=16, pady=8, sticky='w')

        control_frame = ctk.CTkFrame(self.content)
        control_frame.pack(fill='x', padx=20, pady=6)
        ctk.CTkLabel(control_frame, text='Tìm kiếm:', font=('Segoe UI', 14)).pack(side='left', padx=(8,6))
        filtro = ctk.CTkEntry(control_frame, placeholder_text='Tên món', width=260)
        filtro.pack(side='left', padx=(0,12))
        ctk.CTkButton(control_frame, text='Lọc', command=lambda: populate_tree()).pack(side='left')
        ctk.CTkButton(control_frame, text='Thêm món', fg_color='#6D28D9', command=lambda: show_add_item_form()).pack(side='left', padx=10)

        add_menu_frame = ctk.CTkFrame(control_frame)
        add_menu_frame.pack(fill='x', padx=(0,0), pady=(6,0))
        add_menu_frame.pack_forget()

        tree_frame = ctk.CTkFrame(self.content)
        tree_frame.pack(expand=True, fill='both', padx=20, pady=12)
        tree = ttk.Treeview(tree_frame, columns=('id', 'name', 'price'), show='headings', selectmode='browse')
        tree.heading('id', text='ID')
        tree.heading('name', text='Tên món')
        tree.heading('price', text='Giá')
        tree.column('id', width=120, anchor='center')
        tree.column('name', width=400, anchor='w')
        tree.column('price', width=200, anchor='center')
        tree.pack(expand=True, fill='both', side='left', padx=(8,0), pady=8)

        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=tree.yview)
        scrollbar.pack(fill='y', side='right', padx=(0,8), pady=8)
        tree.configure(yscrollcommand=scrollbar.set)

        action_frame = ctk.CTkFrame(self.content)
        action_frame.pack(fill='x', padx=20, pady=(0,20))
        ctk.CTkButton(action_frame, text='Sửa', command=lambda: edit_selected()).pack(side='left', padx=6)
        ctk.CTkButton(action_frame, text='Xóa', fg_color='#EF4444', hover_color='#DC2626', command=lambda: delete_selected()).pack(side='left', padx=6)

        db_path = os.path.join(os.path.dirname(__file__), '..', 'database', 'restaurant.db')
        db_path = os.path.normpath(db_path)

        def populate_tree():
            for i in tree.get_children():
                tree.delete(i)
            q = filtro.get().strip()
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            if q:
                cur.execute("SELECT id, name, price FROM MENU WHERE name LIKE ? ORDER BY id", (f'%{q}%',))
            else:
                cur.execute('SELECT id, name, price FROM MENU ORDER BY id')
            rows = cur.fetchall()
            for r in rows:
                tree.insert('', 'end', values=(r[0], r[1], f'₫{int(r[2]):,}'))
            conn.close()
            count_label.configure(text=str(len(rows)))
            avg_price = sum([float(r[2]) for r in rows]) / len(rows) if rows else 0
            avg_label.configure(text=f'₫{int(avg_price):,}')

        def edit_selected():
            sel = tree.selection()
            if not sel:
                return
            vals = tree.item(sel[0])['values']
            item_id = vals[0]

            def save_edit():
                name = name_e.get().strip()
                try:
                    price = float(price_e.get())
                except ValueError:
                    messagebox.showerror('Lỗi', 'Giá không hợp lệ')
                    return
                conn = sqlite3.connect(db_path)
                cur = conn.cursor()
                cur.execute('UPDATE MENU SET name=?, price=? WHERE id=?', (name, price, item_id))
                conn.commit()
                conn.close()
                edit_win.destroy()
                populate_tree()

            edit_win = ctk.CTkToplevel(self)
            edit_win.title('Sửa món')
            edit_win.geometry('360x260')
            ctk.CTkLabel(edit_win, text='Tên món').pack(pady=(16,4))
            name_e = ctk.CTkEntry(edit_win)
            name_e.pack(padx=16, fill='x')
            name_e.insert(0, vals[1])
            ctk.CTkLabel(edit_win, text='Giá').pack(pady=(12,4))
            price_e = ctk.CTkEntry(edit_win)
            price_e.pack(padx=16, fill='x')
            price_e.insert(0, str(vals[2]).replace('₫','').replace(',',''))
            ctk.CTkButton(edit_win, text='Lưu', command=save_edit).pack(pady=16)

        def show_add_item_form():
            nonlocal add_menu_frame
            if add_menu_frame.winfo_ismapped():
                add_menu_frame.pack_forget()
                return
            for widget in add_menu_frame.winfo_children():
                widget.destroy()

            ctk.CTkLabel(add_menu_frame, text='Thêm món mới', font=('Segoe UI', 14, 'bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=10, pady=(6,8))
            ctk.CTkLabel(add_menu_frame, text='Tên món').grid(row=1, column=0, sticky='w', padx=10, pady=4)
            name_e = ctk.CTkEntry(add_menu_frame)
            name_e.grid(row=1, column=1, sticky='ew', padx=10, pady=4)
            ctk.CTkLabel(add_menu_frame, text='Giá').grid(row=2, column=0, sticky='w', padx=10, pady=4)
            price_e = ctk.CTkEntry(add_menu_frame)
            price_e.grid(row=2, column=1, sticky='ew', padx=10, pady=4)
            add_menu_frame.columnconfigure(1, weight=1)
            ctk.CTkButton(add_menu_frame, text='Thêm', fg_color='#10B981', command=lambda: do_add(name_e, price_e)).grid(row=3, column=0, columnspan=2, pady=12)
            add_menu_frame.pack(fill='x', padx=20, pady=(0,14))

        def do_add(name_e, price_e):
            name = name_e.get().strip()
            try:
                price = float(price_e.get())
            except ValueError:
                messagebox.showerror('Lỗi', 'Giá không hợp lệ')
                return
            conn = sqlite3.connect(db_path)
            cur = conn.cursor()
            cur.execute('INSERT INTO MENU (name, price) VALUES (?, ?)', (name, price))
            conn.commit()
            conn.close()
            name_e.delete(0, 'end')
            price_e.delete(0, 'end')
            populate_tree()

        def delete_selected():
            sel = tree.selection()
            if not sel:
                return
            vals = tree.item(sel[0])['values']
            if messagebox.askyesno('Xác nhận', f'Xóa món {vals[1]}?'):
                conn = sqlite3.connect(db_path)
                cur = conn.cursor()
                cur.execute('DELETE FROM MENU WHERE id=?', (vals[0],))
                conn.commit()
                conn.close()
                populate_tree()

        populate_tree()

    def show_staff_page(self):
        self.page_title.configure(text="Nhân sự")
        self.clear_content()

        header = ctk.CTkFrame(self.content, height=90)
        header.pack(fill='x')
        ctk.CTkLabel(header, text='Quản lý Nhân sự', font=('Segoe UI', 28, 'bold')).pack(side='left', padx=24)

        stats_frame = ctk.CTkFrame(self.content, corner_radius=20)
        stats_frame.pack(fill='x', padx=20, pady=12)
        ctk.CTkLabel(stats_frame, text='Nhân sự đang làm việc', font=('Segoe UI', 14, 'bold')).grid(row=0, column=0, sticky='w', padx=16, pady=12)
        count_label = ctk.CTkLabel(stats_frame, text='3', font=('Segoe UI', 20, 'bold'))
        count_label.grid(row=1, column=0, padx=16, pady=8, sticky='w')

        control_frame = ctk.CTkFrame(self.content)
        control_frame.pack(fill='x', padx=20, pady=6)
        ctk.CTkLabel(control_frame, text='Tìm kiếm:', font=('Segoe UI', 14)).pack(side='left', padx=(8,6))
        filtro = ctk.CTkEntry(control_frame, placeholder_text='Tên nhân viên', width=260)
        filtro.pack(side='left', padx=(0,12))
        ctk.CTkButton(control_frame, text='Lọc', command=lambda: populate_tree()).pack(side='left')
        ctk.CTkButton(control_frame, text='Thêm nhân viên', fg_color='#6D28D9', command=lambda: show_add_staff_form()).pack(side='left', padx=10)

        add_staff_frame = ctk.CTkFrame(control_frame)
        add_staff_frame.pack(fill='x', padx=(0,0), pady=(6,0))
        add_staff_frame.pack_forget()

        tree_frame = ctk.CTkFrame(self.content)
        tree_frame.pack(expand=True, fill='both', padx=20, pady=12)
        tree = ttk.Treeview(tree_frame, columns=('id', 'name', 'role'), show='headings', selectmode='browse')
        tree.heading('id', text='ID')
        tree.heading('name', text='Tên')
        tree.heading('role', text='Vai trò')
        tree.column('id', width=120, anchor='center')
        tree.column('name', width=360, anchor='w')
        tree.column('role', width=200, anchor='center')
        tree.pack(expand=True, fill='both', side='left', padx=(8,0), pady=8)

        scrollbar = ttk.Scrollbar(tree_frame, orient='vertical', command=tree.yview)
        scrollbar.pack(fill='y', side='right', padx=(0,8), pady=8)
        tree.configure(yscrollcommand=scrollbar.set)

        action_frame = ctk.CTkFrame(self.content)
        action_frame.pack(fill='x', padx=20, pady=(0,20))
        ctk.CTkButton(action_frame, text='Xóa', fg_color='#EF4444', hover_color='#DC2626', command=lambda: delete_selected()).pack(side='left', padx=6)

        employee_data = [
            (1, 'Nguyễn A', 'Quản lý'),
            (2, 'Trần B', 'Nhân viên bàn'),
            (3, 'Lê C', 'Nhân viên bếp')
        ]

        def populate_tree():
            for i in tree.get_children():
                tree.delete(i)
            q = filtro.get().strip().lower()
            filtered = [e for e in employee_data if q in e[1].lower() or q in e[2].lower()]
            for r in filtered:
                tree.insert('', 'end', values=r)
            count_label.configure(text=str(len(filtered)))

        def show_add_staff_form():
            nonlocal add_staff_frame
            if add_staff_frame.winfo_ismapped():
                add_staff_frame.pack_forget()
                return
            for widget in add_staff_frame.winfo_children():
                widget.destroy()

            ctk.CTkLabel(add_staff_frame, text='Thêm nhân viên mới', font=('Segoe UI', 14, 'bold')).grid(row=0, column=0, columnspan=2, sticky='w', padx=10, pady=(6,8))
            ctk.CTkLabel(add_staff_frame, text='Tên nhân viên').grid(row=1, column=0, sticky='w', padx=10, pady=4)
            name_e = ctk.CTkEntry(add_staff_frame)
            name_e.grid(row=1, column=1, sticky='ew', padx=10, pady=4)
            ctk.CTkLabel(add_staff_frame, text='Vai trò').grid(row=2, column=0, sticky='w', padx=10, pady=4)
            role_e = ctk.CTkEntry(add_staff_frame)
            role_e.grid(row=2, column=1, sticky='ew', padx=10, pady=4)
            add_staff_frame.columnconfigure(1, weight=1)
            ctk.CTkButton(add_staff_frame, text='Thêm', fg_color='#10B981', command=lambda: do_add(name_e, role_e)).grid(row=3, column=0, columnspan=2, pady=12)
            add_staff_frame.pack(fill='x', padx=20, pady=(0,14))

        def do_add(name_e, role_e):
            name = name_e.get().strip()
            role = role_e.get().strip()
            if not name or not role:
                messagebox.showerror('Lỗi', 'Vui lòng nhập tên và vai trò')
                return
            employee_data.append((len(employee_data)+1, name, role))
            name_e.delete(0, 'end')
            role_e.delete(0, 'end')
            populate_tree()

        def delete_selected():
            sel = tree.selection()
            if not sel:
                return
            vals = tree.item(sel[0])['values']
            if messagebox.askyesno('Xác nhận', f'Xóa nhân viên {vals[1]}?'):
                idx = next((i for i,v in enumerate(employee_data) if v[0]==vals[0]), None)
                if idx is not None:
                    employee_data.pop(idx)
                populate_tree()

        populate_tree()

    def update_clock(self):
        now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.clock_label.configure(text=now)
        self.after(1000, self.update_clock)


if __name__ == '__main__':
    app = Dashboard()
    app.mainloop()
