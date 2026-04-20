from tkinter import *
from tkinter import ttk, messagebox, filedialog
import pymysql
import csv
from datetime import datetime

class MovieSystem:
    def __init__(self, root):
        self.root = root
        self.root.geometry('1500x800+1+1')
        self.root.title('Movie Information System')
        self.root.configure(background="#F2F3F4")
        self.root.resizable(False, False)
        
        # Variables 
        self.movie_id_var = StringVar()
        self.title_var = StringVar()
        self.director_var = StringVar()
        self.year_var = StringVar()
        self.region_var = StringVar()
        self.genre_var = StringVar()
        self.rating_var = StringVar()
        
        # Filter Variables
        self.filter_genre = StringVar(value="All")
        self.filter_region = StringVar()
        self.filter_year = StringVar()
        self.search_keyword = StringVar()
        self.director_search = StringVar()
        self.actor_search = StringVar()

        # Input Variables
        self.user_rating_var = StringVar()
        self.priority_var = StringVar()
        
        # Pagination & State
        self.current_page = 1
        self.selected_genre = StringVar(value="All")
        self.current_view_title = ""
        self.show_my_list_var = IntVar(value=0)
        
        # Login State
        self.logged_in_user = None
        self.username_var = StringVar()
        self.password_var = StringVar()

        title = Label(
            self.root,
            text='Movie Information System',
            bg="#E2A82B",
            font=('monospace', 16, 'bold'),
            fg='white'
        )
        title.pack(fill=X)

        self.show_login()

    def get_conn(self):
        return pymysql.Connect(host='localhost', user='root', password='805925808zgy', database='movie_system')

    def show_login(self):
        """显示登录界面"""
        self.clear_window()
        self.logged_in_user = None
        
        Login_Frame = Frame(self.root, bg='white')
        Login_Frame.place(x=550, y=250, width=400, height=300)
        
        lbl_title = Label(Login_Frame, text='用户登录', bg='white', font=('monospace', 20, 'bold'), fg="#E2A82B")
        lbl_title.pack(pady=30)
        
        # 用户名
        Label(Login_Frame, text='用户名:', bg='white', font=('monospace', 12)).place(x=50, y=100)
        Entry(Login_Frame, textvariable=self.username_var, width=20, font=('monospace', 11), bd=2).place(x=150, y=100)
        
        # 密码
        Label(Login_Frame, text='密码:', bg='white', font=('monospace', 12)).place(x=50, y=150)
        password_entry = Entry(Login_Frame, textvariable=self.password_var, width=20, font=('monospace', 11), bd=2, show='*')
        password_entry.place(x=150, y=150)
        
        # 登录按钮
        btn_login = Button(Login_Frame, text='登录', bg='#E2A82B', fg='white', font=('monospace', 12, 'bold'),
                           command=self.login, width=15, height=2)
        btn_login.place(x=125, y=200)
        
        # 提示：按Enter键登录
        password_entry.bind('<Return>', lambda e: self.login())

    def login(self):
        """处理登录"""
        username = self.username_var.get().strip()
        password = self.password_var.get().strip()
        
        if not username or not password:
            messagebox.showerror("错误", "请输入用户名和密码！")
            return
        
        # 简单的登录验证（可以根据需要连接数据库验证）
        # 这里使用简单的硬编码验证，您可以根据需要修改为数据库验证
        try:
            conn = self.get_conn()
            cur = conn.cursor()
            # 假设有一个users表，如果没有可以创建或使用简单验证
            cur.execute("SHOW TABLES LIKE 'users'")
            table_exists = cur.fetchone()
            
            if table_exists:
                cur.execute("SELECT username FROM users WHERE username=%s AND password=%s", (username, password))
                user = cur.fetchone()
                if user:
                    self.logged_in_user = username
                    conn.close()
                    self.create_main_menu()
                else:
                    conn.close()
                    messagebox.showerror("错误", "用户名或密码错误！")
            else:
                # 如果没有users表，使用简单验证（默认用户名：admin，密码：admin）
                if username == "admin" and password == "admin":
                    self.logged_in_user = username
                    self.create_main_menu()
                else:
                    messagebox.showerror("错误", "用户名或密码错误！\n默认：用户名=admin, 密码=admin")
        except Exception as e:
            messagebox.showerror("错误", f"登录失败：{str(e)}")

    def logout(self):
        """退出登录"""
        result = messagebox.askyesno("确认退出", "确定要退出登录吗？")
        if result:
            self.username_var.set("")
            self.password_var.set("")
            self.show_login()

    def create_main_menu(self):
        self.clear_window()
        
        Menu_Frame = Frame(self.root, bg='white')
        Menu_Frame.place(x=450, y=100, width=700, height=520)

        lbl_title = Label(Menu_Frame, text='Main Menu', bg='white', font=('monospace', 20, 'bold'), fg="#E2A82B")
        lbl_title.pack(pady=20)

        btn_font = ('monospace', 12, 'bold')
        
        btn1 = Button(Menu_Frame, text='Browse Movies(Movie Catalog)', bg='#F2F3F4', font=btn_font, fg='black',
                      command=self.show_user_browse)
        btn1.place(x=130, y=60, width=400, height=45)

        btn2 = Button(Menu_Frame, text='Director Catalog', bg="#F2F3F4", font=btn_font, fg='black',
                      command=self.show_director_view)
        btn2.place(x=130, y=120, width=400, height=45)

        btn_actor = Button(Menu_Frame, text='Actor Catalog', bg="#F2F3F4", font=btn_font, fg='black',
                           command=self.show_actor_view)
        btn_actor.place(x=130, y=180, width=400, height=45)

        btn3 = Button(Menu_Frame, text='My Watched History', bg="#F2F3F4", font=btn_font, fg='black',
                      command=self.show_watch_history)
        btn3.place(x=130, y=240, width=400, height=45)

        btn4 = Button(Menu_Frame, text='My ToWatchlist', bg='#F2F3F4', font=btn_font, fg='black',
                      command=self.show_watchlist)
        btn4.place(x=130, y=300, width=400, height=45)
        
        btn5 = Button(Menu_Frame, text='Admin Panel', bg="#F2F3F4", font=btn_font, fg='red',
                      command=self.show_movie_management)
        btn5.place(x=130, y=360, width=400, height=45)
        
        # 显示当前登录用户
        if self.logged_in_user:
            lbl_user = Label(Menu_Frame, text=f'当前用户: {self.logged_in_user}', bg='white', 
                            font=('monospace', 10), fg='gray')
            lbl_user.place(x=130, y=420)
        
        # 退出登录按钮
        btn_logout = Button(Menu_Frame, text='退出登录', bg='#E74C3C', font=btn_font, fg='white',
                           command=self.logout)
        btn_logout.place(x=130, y=450, width=400, height=45)

    def setup_right_details(self, parent):
        """Creates the Info display in Manage_Frame"""
        lbl_title = Label(parent, text='Movie you selected', bg='white', fg="black", font=('monospace', 18, 'bold'), wraplength=400)
        lbl_title.pack(pady=10)
        
        lbl_info = Label(parent, text='movie_information', bg='white', justify=CENTER, fg='black', font=('monospace', 14))
        lbl_info.pack()
        
        lbl_status = Label(parent, text='', bg='white', font=('monospace', 10, 'bold'))
        lbl_status.pack(pady=5)
        
        lbl_actors = Label(parent, text='Cast:', bg='white', justify=LEFT, fg="black", font=('monospace', 11), wraplength=400)
        lbl_actors.pack(pady=5)
        
        lbl_desc=Label(parent,text='movie-description',bg='white',justify=LEFT,fg='black',font=('monospace', 13))
        lbl_desc.pack(pady=10, padx=3)
        txt_desc = Text(parent,height=6, width=50, bg='#F2F3F4', wrap='word', bd=2)
        txt_desc.pack(padx=10)
        return lbl_title, lbl_info, lbl_status, lbl_actors, txt_desc

    def update_movie_details(self, movie_id, lbl_title, lbl_info, lbl_status, lbl_actors, txt_desc):
        conn = self.get_conn()
        cur = conn.cursor()
        
        # Basic Info
        cur.execute("SELECT title, director, year, region, genre, douban_rating, description FROM movies WHERE movie_id=%s", (movie_id,))
        res = cur.fetchone()
        
        if res:
            lbl_title.config(text=res[0])
            info_text = f"Director: {res[1]}\n{res[2]} | {res[3]}\n{res[4]} | Rating: {res[5]}"
            lbl_info.config(text=info_text)
            txt_desc.delete('1.0', END)
            txt_desc.insert('1.0', res[6])
        
        # Fetch Actors
        cur.execute("""
            SELECT a.name, mv.role_name, mv.is_lead 
            FROM actors a 
            JOIN movie_actors mv ON a.actor_id = mv.actor_id 
            WHERE mv.movie_id = %s 
            ORDER BY mv.is_lead DESC, a.name
        """, (movie_id,))
        actors = cur.fetchall()
        
        if actors:
            lead_actors = [f"{a[0]} ({a[1]})" if a[1] else a[0] for a in actors if a[2]]
            support_actors = [a[0] for a in actors if not a[2]]
            
            cast_text = ",".join(lead_actors) if lead_actors else ""
            if support_actors:
                cast_text += ("\n" if cast_text else "") + "Supporting: " + ", ".join(support_actors[:3])
            lbl_actors.config(text=f"Cast: {cast_text}" if cast_text else "Not available cast ")
        else:
            lbl_actors.config(text="No available cast ")
        
        # Status Check
        cur.execute("SELECT user_rating FROM watch_history WHERE movie_id=%s", (movie_id,))
        watched = cur.fetchone()
        cur.execute("SELECT priority FROM watchlist WHERE movie_id=%s", (movie_id,))
        wanted = cur.fetchone()
        
        if watched:
            lbl_status.config(text=f"Watched ({watched[0]})", fg="black")
        elif wanted:
            lbl_status.config(text=f"Plan to watch (Pri: {wanted[0]})", fg="black")
        else:
            lbl_status.config(text="Watched?", fg="gray")
        conn.close()

    def show_user_browse(self):
        self.setup_common_layout("Browse Movies", self.fetch_browse_data)

        # Reviews Section
        lbl_review = Label(self.Manage_Frame, text='Audience Reviews', bg='white', font=('monospace', 13, 'bold'), fg='black')
        lbl_review.place(x=5, y=360)
        
        review_frame = Frame(self.Manage_Frame, bg='white')
        review_frame.place(x=5, y=390, width=450, height=260)
        
        self.review_tree = ttk.Treeview(review_frame, columns=('Date', 'Score', 'Review'), show='headings')
        self.review_tree.heading('Date', text='Date'); self.review_tree.column('Date', width=70)
        self.review_tree.heading('Score', text='Score'); self.review_tree.column('Score', width=40)
        self.review_tree.heading('Review', text='Review'); self.review_tree.column('Review', width=260)
        self.review_tree.pack(fill=BOTH, expand=True)

        self.fetch_browse_data(1)

    def on_browse_select(self, movie_id):
        self.update_movie_details(movie_id, self.lbl_det_title, self.lbl_det_info, self.lbl_det_status, self.lbl_det_actors, self.txt_det_desc)
        
        for i in self.review_tree.get_children(): self.review_tree.delete(i)
        conn = self.get_conn(); cur = conn.cursor()
        
        cur.execute("SELECT user_rating FROM watch_history WHERE movie_id=%s", (movie_id,))
        my_rating = cur.fetchone()
        self.review_tree.tag_configure('mine', foreground='blue', font=('monospace', 9, 'bold'))
        
        cur.execute("SELECT watch_date, user_rating, review FROM watch_history WHERE movie_id=%s ORDER BY watch_date DESC", (movie_id,))
        for r in cur.fetchall():
            if my_rating and r[1] == my_rating[0]:
                self.review_tree.insert('', 0, values=r, tags=('mine',))
            else:
                self.review_tree.insert('', 'end', values=r)
        conn.close()

    # Actor view
    def show_actor_view(self):
        self.clear_window()
        
        # Search Frame
        Search_Frame = Frame(self.root, bg="#E2A82B")
        Search_Frame.place(x=0, y=35, width=1050, height=60)

        lbl_search = Label(Search_Frame, text='Actor Name', bg='White', width=10)
        lbl_search.place(x=10, y=12)
        search_Entry = Entry(Search_Frame, justify='left', textvariable=self.actor_search, bd='2')
        search_Entry.place(x=100, y=12, width=150)
        search_btn = Button(Search_Frame, text='Search', bg='#E2A82B', fg='white', command=self.load_actors)
        search_btn.place(x=260, y=10, width=80, height=25)
        back_btn = Button(Search_Frame, text='Back', bg='#B36420', fg='white', command=self.create_main_menu)
        back_btn.place(x=950, y=10, width=80, height=25)

        # Actor List Frame
        Actor_List_Frame = Frame(self.root, bg='white')
        Actor_List_Frame.place(x=1, y=90, width=250, height=700)
        
        Label(Actor_List_Frame, text="Actors List", bg="#E2A82B", fg="white", font=('monospace', 12, 'bold')).pack(fill=X)
        
        scr = Scrollbar(Actor_List_Frame)
        scr.pack(side=RIGHT, fill=Y)
        self.actor_listbox = Listbox(Actor_List_Frame, yscrollcommand=scr.set, font=('monospace', 11))
        self.actor_listbox.pack(fill=BOTH, expand=True)
        scr.config(command=self.actor_listbox.yview)
        self.actor_listbox.bind('<<ListboxSelect>>', self.on_actor_list_click)

        # Movie Table
        Movie_Detail_Frame = Frame(self.root, bg='brown')
        Movie_Detail_Frame.place(x=260, y=90, width=780, height=700)
        
        self.actor_table = ttk.Treeview(Movie_Detail_Frame, columns=('ID', 'Title', 'Year', 'Role', 'Rating'), show='headings')
        self.actor_table.heading('ID', text='ID'); self.actor_table.column('ID', width=30)
        self.actor_table.heading('Title', text='Title'); self.actor_table.column('Title', width=250)
        self.actor_table.heading('Year', text='Year'); self.actor_table.column('Year', width=60)
        self.actor_table.heading('Role', text='Role'); self.actor_table.column('Role', width=150)
        self.actor_table.heading('Rating', text='Score'); self.actor_table.column('Rating', width=60)
        self.actor_table.pack(fill=BOTH, expand=True)
        self.actor_table.bind('<ButtonRelease-1>', self.on_actor_movie_click)

        # Manage Frame
        self.Manage_Frame = Frame(self.root, bg='white')
        self.Manage_Frame.place(x=1050, y=35, width=440, height=700)
        
        self.lbl_det_title, self.lbl_det_info, self.lbl_det_status, self.lbl_det_actors, self.txt_det_desc = self.setup_right_details(self.Manage_Frame)
        
        Label(self.Manage_Frame, text=" ", bg='white').pack()
        Label(self.Manage_Frame, text='Actor Info', bg='white', font=('monospace', 11, 'bold'), fg="black").pack(pady=5)
        
        self.lbl_actor_name = Label(self.Manage_Frame, text='Select an actor', bg='white', font=('monospace', 10, 'bold'))
        self.lbl_actor_name.pack()
        
        self.txt_actor_bio = Text(self.Manage_Frame, height=10, width=50, bg='#F2F3F4', wrap='word', bd=2)
        self.txt_actor_bio.pack(pady=5, padx=10)

        self.load_actors()

    def load_actors(self):
        self.actor_listbox.delete(0, END)
        conn = self.get_conn(); cur = conn.cursor()
        sql = "SELECT DISTINCT name FROM actors"
        if self.actor_search.get(): 
            sql += f" WHERE name LIKE '%{self.actor_search.get()}%'"
        sql += " ORDER BY name"
        cur.execute(sql)
        for row in cur.fetchall(): 
            self.actor_listbox.insert(END, row[0])
        conn.close()

    def on_actor_list_click(self, event):
        idx = self.actor_listbox.curselection()
        if not idx: return
        actor_name = self.actor_listbox.get(idx)
        
        # Update Table
        for i in self.actor_table.get_children(): 
            self.actor_table.delete(i)
        conn = self.get_conn(); cur = conn.cursor()
        cur.execute("""
            SELECT m.movie_id, m.title, m.year, ma.role_name, m.douban_rating 
            FROM movies m 
            JOIN movie_actors ma ON m.movie_id = ma.movie_id 
            JOIN actors a ON ma.actor_id = a.actor_id 
            WHERE a.name = %s 
            ORDER BY m.year DESC
        """, (actor_name,))
        
        for row in cur.fetchall(): 
            display_row = (row[0], row[1], row[2], row[3] if row[3] else '-', row[4])
            self.actor_table.insert('', 'end', values=display_row)
        
        # Update Bio
        cur.execute("SELECT birth_year, region, bio FROM actors WHERE name=%s", (actor_name,))
        a_info = cur.fetchone()
        self.lbl_actor_name.config(text=f"{actor_name}")
        self.txt_actor_bio.delete('1.0', END)
        if a_info:
            self.txt_actor_bio.insert('1.0', f"Born: {a_info[0]} | {a_info[1]}\n\n{a_info[2]}")
        else:
            self.txt_actor_bio.insert('1.0', "No bio available.")
        conn.close()

    def on_actor_movie_click(self, event):
        item = self.actor_table.focus()
        if not item: return
        mid = self.actor_table.item(item)['values'][0]
        self.update_movie_details(mid, self.lbl_det_title, self.lbl_det_info, self.lbl_det_status, self.lbl_det_actors, self.txt_det_desc)

    # director view
    def show_director_view(self):
        self.clear_window()
        
        Search_Frame = Frame(self.root, bg="#DEA220")
        Search_Frame.place(x=0, y=33, width=1050, height=60)

        lbl_search = Label(Search_Frame, text='Director Name', bg='White', width=15)
        lbl_search.place(x=15, y=12)
        search_Entry = Entry(Search_Frame,  textvariable=self.director_search, bd='2')
        search_Entry.place(x=155, y=12, width=100)
        search_btn = Button(Search_Frame, text='Search', bg='#E2A82B', fg='white', command=self.load_directors)
        search_btn.place(x=270, y=10, width=80, height=25)
        back_btn = Button(Search_Frame, text='Back', bg='#B36420', fg='white', command=self.create_main_menu)
        back_btn.place(x=950, y=10, width=80, height=25)

        Dir_List_Frame = Frame(self.root, bg='white')
        Dir_List_Frame.place(x=1, y=90, width=250, height=700)
        
        Label(Dir_List_Frame, text="Directors List", bg="#E2A82B", fg="white", font=('monospace', 12, 'bold')).pack(fill=X)
        
        scr = Scrollbar(Dir_List_Frame)
        scr.pack(side=RIGHT, fill=Y)
        self.dir_listbox = Listbox(Dir_List_Frame, yscrollcommand=scr.set, font=('monospace', 11))
        self.dir_listbox.pack(fill=BOTH, expand=True)
        scr.config(command=self.dir_listbox.yview)
        self.dir_listbox.bind('<<ListboxSelect>>', self.on_director_list_click)

        Movie_Detail_Frame = Frame(self.root, bg='brown')
        Movie_Detail_Frame.place(x=260, y=90, width=780, height=700)
        
        self.dir_table = ttk.Treeview(Movie_Detail_Frame, columns=('ID', 'Title', 'Year', 'Rating'), show='headings')
        self.dir_table.heading('ID', text='ID'); self.dir_table.column('ID', width=30)
        self.dir_table.heading('Title', text='Title'); self.dir_table.column('Title', width=300)
        self.dir_table.heading('Year', text='Year'); self.dir_table.column('Year', width=80)
        self.dir_table.heading('Rating', text='Score'); self.dir_table.column('Rating', width=60)
        self.dir_table.pack(fill=BOTH, expand=True)
        self.dir_table.bind('<ButtonRelease-1>', self.on_dir_movie_click)

        self.Manage_Frame = Frame(self.root, bg='white')
        self.Manage_Frame.place(x=1050, y=35, width=440, height=700)
        
        self.lbl_det_title, self.lbl_det_info, self.lbl_det_status, self.lbl_det_actors, self.txt_det_desc = self.setup_right_details(self.Manage_Frame)
        
        Label(self.Manage_Frame, text=" ", bg='white').pack()
        Label(self.Manage_Frame, text='Director info', bg='white', font=('monospace', 11, 'bold'), fg="black").pack(pady=5)
        
        self.lbl_dir_name = Label(self.Manage_Frame, text='Select a director', bg='white', font=('monospace', 10, 'bold'))
        self.lbl_dir_name.pack()
        
        self.txt_dir_bio = Text(self.Manage_Frame, height=10, width=50, bg='#F2F3F4', wrap='word', bd=2)
        self.txt_dir_bio.pack(pady=5, padx=10)

        self.load_directors()

    def load_directors(self):
        self.dir_listbox.delete(0, END)
        conn = self.get_conn(); cur = conn.cursor()
        
        sql = "SELECT name FROM directors"
        if self.director_search.get(): 
            sql += f" WHERE name LIKE '%{self.director_search.get()}%'"
        sql += " ORDER BY name"
        cur.execute(sql)
        for row in cur.fetchall(): self.dir_listbox.insert(END, row[0])
        conn.close()

    def on_director_list_click(self, event):
        idx = self.dir_listbox.curselection()
        if not idx: return
        director_name = self.dir_listbox.get(idx)
        
        for i in self.dir_table.get_children(): 
            self.dir_table.delete(i)
        
        conn = self.get_conn(); cur = conn.cursor()
        
        cur.execute("""
            SELECT m.movie_id, m.title, m.year, m.douban_rating 
            FROM movies m 
            JOIN directors d ON m.director_id = d.director_id 
            WHERE d.name = %s 
            ORDER BY m.year DESC
        """, (director_name,))
        
        for row in cur.fetchall(): 
            self.dir_table.insert('', 'end', values=row)
        
        cur.execute("SELECT birth_year, region, bio FROM directors WHERE name=%s", (director_name,))
        d_info = cur.fetchone()
        self.lbl_dir_name.config(text=f"{director_name}")
        self.txt_dir_bio.delete('1.0', END)
        if d_info:
            self.txt_dir_bio.insert('1.0', f"Born: {d_info[0]} | {d_info[1]}\n\n{d_info[2]}")
        else:
            self.txt_dir_bio.insert('1.0', "No bio available.")
        conn.close()

    def on_dir_movie_click(self, event):
        item = self.dir_table.focus()
        if not item: return
        mid = self.dir_table.item(item)['values'][0]
        self.update_movie_details(mid, self.lbl_det_title, self.lbl_det_info, self.lbl_det_status, self.lbl_det_actors, self.txt_det_desc)

    def show_watch_history(self):
        self.setup_common_layout("My Watched History", self.fetch_browse_data)
        
        lbl_add = Label(self.Manage_Frame, text='Add/Update Review', bg='white', font=('monospace', 11, 'bold'), fg='black')
        lbl_add.place(x=10, y=360)
        
        f_form = Frame(self.Manage_Frame, bg='white')
        f_form.place(x=10, y=390, width=420, height=260)
        
        Label(f_form, text="Date (YYYY-MM-DD):", bg='white').pack(anchor='w')
        self.e_date = Entry(f_form, bd=2, justify='center'); self.e_date.insert(0, datetime.now().strftime('%Y-%m-%d')); self.e_date.pack(fill=X)
        
        Label(f_form, text="Rating (0-10):", bg='white').pack(anchor='w')
        self.e_rating = Entry(f_form, bd=2, justify='center'); self.e_rating.pack(fill=X)
        
        Label(f_form, text="Review:", bg='white').pack(anchor='w')
        self.t_review = Text(f_form, height=5, bd=2); self.t_review.pack(fill=X)
        
        btn_save = Button(f_form, text="Save Record", bg='#E2A82B', fg='white', font=('monospace', 10, 'bold'),
                          command=self.save_history_record)
        btn_save.pack(pady=10, fill=X)

        btn_delete = Button(f_form, text="Delete Record", bg="#C13526", fg='white', font=('monospace', 10, 'bold'),
                    command=self.delete_history_record)
        btn_delete.pack(pady=5, fill=X)
        
        self.fetch_browse_data(1)

    def on_history_select(self, mid):
        self.update_movie_details(mid, self.lbl_det_title, self.lbl_det_info, self.lbl_det_status, self.lbl_det_actors, self.txt_det_desc)
        conn = self.get_conn(); cur = conn.cursor()
        cur.execute("SELECT watch_date, user_rating, review FROM watch_history WHERE movie_id=%s", (mid,))
        row = cur.fetchone()
        self.e_rating.delete(0, END); self.t_review.delete('1.0', END)
        if row:
            self.e_date.delete(0, END); self.e_date.insert(0, str(row[0]))
            self.e_rating.insert(0, str(row[1]))
            self.t_review.insert('1.0', row[2])
        conn.close()

    def save_history_record(self):
        item = self.browse_table.focus()
        if not item: messagebox.showerror("Error", "Select a movie!"); return
        mid = self.browse_table.item(item)['values'][0]
        conn = self.get_conn(); cur = conn.cursor()
        cur.execute("SELECT history_id FROM watch_history WHERE movie_id=%s", (mid,))
        exists = cur.fetchone()
        try:
            if exists:
                cur.execute("UPDATE watch_history SET watch_date=%s, user_rating=%s, review=%s WHERE movie_id=%s",
                            (self.e_date.get(), self.e_rating.get(), self.t_review.get("1.0", END), mid))
            else:
                cur.execute("INSERT INTO watch_history (movie_id, watch_date, user_rating, review) VALUES (%s,%s,%s,%s)",
                            (mid, self.e_date.get(), self.e_rating.get(), self.t_review.get("1.0", END)))
            conn.commit(); messagebox.showinfo("Success", "Saved!"); self.fetch_browse_data(self.current_page)
        except Exception as e: messagebox.showerror("Error", str(e))
        conn.close()

    def delete_history_record(self):
      """Delete watch history record"""
      item = self.browse_table.focus()
      if not item:
          messagebox.showerror("Error", "Please select a movie!")
          return
    
      mid = self.browse_table.item(item)['values'][0]
      movie_title = self.browse_table.item(item)['values'][1]
    
      # Confirm deletion
      result = messagebox.askyesno(
        "Confirm Deletion",
        f"Are you sure you want to delete the watch history for:\n\n'{movie_title}'?"
      )
    
      if result:
          try:
              conn = self.get_conn()
              cur = conn.cursor()
              cur.execute("DELETE FROM watch_history WHERE movie_id=%s", (mid,))
              conn.commit()
              conn.close()
            
              messagebox.showinfo("Success", "Watch history deleted!")
              self.fetch_browse_data(self.current_page)
            
            # Clear form fields
              self.e_rating.delete(0, END)
              self.t_review.delete('1.0', END)
              self.e_date.delete(0, END)
              self.e_date.insert(0, datetime.now().strftime('%Y-%m-%d'))
            
          except Exception as e:
              messagebox.showerror("Error", f"Failed to delete record: {str(e)}")

    def show_watchlist(self):
        self.setup_common_layout("My ToWatchlist", self.fetch_browse_data)
        
        lbl_add = Label(self.Manage_Frame, text='To watch List', bg='white', font=('monospace', 11, 'bold'), fg='#2ECC71')
        lbl_add.place(x=10, y=320)
        
        f_form = Frame(self.Manage_Frame, bg='white')
        f_form.place(x=10, y=350, width=420, height=200)
        
        Label(f_form, text="Priority (1-5):", bg='white').pack(anchor='w')
        self.e_priority = Entry(f_form, bd=2, justify='center'); self.e_priority.insert(0, "3"); self.e_priority.pack(fill=X)
        
        btn_add = Button(f_form, text="Add/Update", bg='#2ECC71', fg='white', font=('monospace', 10, 'bold'),
                         command=self.save_watchlist_record)
        btn_add.pack(pady=10, fill=X)
        
        btn_del = Button(f_form, text="Remove", bg='#D6585E', fg='white', font=('monospace', 10, 'bold'),
                         command=self.remove_watchlist_record)
        btn_del.pack(pady=5, fill=X)
        
        self.fetch_browse_data(1)

        Recommend_Frame = Frame(self.root, bg="#EBF4F4")
        Recommend_Frame.place(x=1, y=440, width=1055, height=250)
        
        title_bar = Frame(Recommend_Frame, bg="#E2A82B")
        title_bar.pack(fill=X)
        
        Label(title_bar, text='Guess You Want to Watch', bg="#E2A82B", 
              font=('monospace', 13, 'bold'), fg='white').pack(side=LEFT, padx=10, pady=5)
        
        self.lbl_fav_genre = Label(title_bar, text='', 
                                   bg="#E2A82B", font=('monospace', 10), fg='#F8F9F9')
        self.lbl_fav_genre.pack(side=LEFT, padx=10)
        
        rec_table_frame = Frame(Recommend_Frame, bg='white')
        rec_table_frame.pack(fill=BOTH, expand=True, padx=2, pady=2)
        
        Scroll_X_rec = Scrollbar(rec_table_frame, orient='horizontal')
        Scroll_Y_rec = Scrollbar(rec_table_frame, orient='vertical')
        
        self.recommend_tree = ttk.Treeview(rec_table_frame, 
                                           columns=('ID', 'Title', 'Director', 'Year', 'Genre', 'Rating'),
                                           xscrollcommand=Scroll_X_rec.set, 
                                           yscrollcommand=Scroll_Y_rec.set,
                                           show='headings')
        
        self.recommend_tree.heading('ID', text='ID')
        self.recommend_tree.column('ID', width=40)
        self.recommend_tree.heading('Title', text='Title')
        self.recommend_tree.column('Title', width=300)
        self.recommend_tree.heading('Director', text='Director')
        self.recommend_tree.column('Director', width=120)
        self.recommend_tree.heading('Year', text='Year')
        self.recommend_tree.column('Year', width=60)
        self.recommend_tree.heading('Genre', text='Genre')
        self.recommend_tree.column('Genre', width=80)
        self.recommend_tree.heading('Rating', text='Rating')
        self.recommend_tree.column('Rating', width=60)
        
        self.recommend_tree.pack(side=LEFT, fill=BOTH, expand=True)
        Scroll_Y_rec.pack(side=RIGHT, fill=Y)
        Scroll_Y_rec.config(command=self.recommend_tree.yview)
        Scroll_X_rec.pack(side=BOTTOM, fill=X)
        Scroll_X_rec.config(command=self.recommend_tree.xview)
        
        self.recommend_tree.bind('<ButtonRelease-1>', self.on_recommend_click)
        
        self.load_recommendations()
    
    # algorithm
    def load_recommendations(self):
        for i in self.recommend_tree.get_children(): 
            self.recommend_tree.delete(i)
        
        conn = self.get_conn()
        cur = conn.cursor()
        
        cur.execute("""
            SELECT m.genre, COUNT(*) as watch_count 
            FROM watch_history w 
            JOIN movies m ON w.movie_id = m.movie_id 
            GROUP BY m.genre 
            ORDER BY watch_count DESC 
            LIMIT 1
        """)
        
        fav_genre_row = cur.fetchone()
        
        if not fav_genre_row:
            self.lbl_fav_genre.config(text="Watch some movies to get recommendations!")
            conn.close()
            return
        
        fav_genre = fav_genre_row[0]
        
        cur.execute("""
            SELECT m.movie_id, m.title, m.director, m.year, m.genre, m.douban_rating 
            FROM movies m 
            WHERE m.genre = %s 
            AND m.movie_id NOT IN (SELECT movie_id FROM watch_history)
            AND m.movie_id NOT IN (SELECT movie_id FROM watchlist)
            ORDER BY m.douban_rating DESC 
            LIMIT 10
        """, (fav_genre,))
        
        recommendations = cur.fetchall()
        
        for rec in recommendations:
            self.recommend_tree.insert('', 'end', values=rec)
        
        conn.close()

    def on_recommend_click(self, event):
        item = self.recommend_tree.focus()
        if not item: return
        
        values = self.recommend_tree.item(item)['values']
        if values:
            movie_id = values[0]
            self.update_movie_details(movie_id, self.lbl_det_title, self.lbl_det_info, 
                                     self.lbl_det_status, self.lbl_det_actors, self.txt_det_desc)
            self.select_movie_in_browse_table(movie_id)

    def select_movie_in_browse_table(self, movie_id):
        for item in self.browse_table.get_children():
            if self.browse_table.item(item)['values'][0] == movie_id:
                self.browse_table.selection_set(item)
                self.browse_table.focus(item)
                self.browse_table.see(item)
                break
   
    def on_watchlist_select(self, mid):
        self.update_movie_details(mid, self.lbl_det_title, self.lbl_det_info, self.lbl_det_status, self.lbl_det_actors, self.txt_det_desc)
        conn = self.get_conn(); cur = conn.cursor()
        cur.execute("SELECT priority FROM watchlist WHERE movie_id=%s", (mid,))
        row = cur.fetchone()
        self.e_priority.delete(0, END)
        if row: self.e_priority.insert(0, str(row[0]))
        else: self.e_priority.insert(0, "3")#default priority value
        conn.close()

    def save_watchlist_record(self):
        recommand_item = self.recommend_tree.focus()
        main_item = self.browse_table.focus()
        
        mid = None
        
        if recommand_item:
            recommand_values = self.recommend_tree.item(recommand_item)['values']
            if recommand_values:
                mid = recommand_values[0]
        
        if not mid and main_item:
            main_values = self.browse_table.item(main_item)['values']
            if main_values:
                mid = main_values[0]
        
        if not mid:
            messagebox.showerror("Error", "Select a movie from either table!")
            return
        
        conn = self.get_conn(); cur = conn.cursor()
        cur.execute("SELECT watchlist_id FROM watchlist WHERE movie_id=%s", (mid,))
        exists = cur.fetchone()
        try:
            if exists:
                cur.execute("UPDATE watchlist SET priority=%s, added_date=NOW() WHERE movie_id=%s", (self.e_priority.get(), mid))
            else:
                cur.execute("INSERT INTO watchlist (movie_id, priority, added_date) VALUES (%s,%s,NOW())", (mid, self.e_priority.get()))
            conn.commit(); messagebox.showinfo("Success", "Added to Watchlist!"); self.fetch_browse_data(self.current_page)
            self.load_recommendations()
        except Exception as e: messagebox.showerror("Error", str(e))
        conn.close()
        
    def remove_watchlist_record(self):
        item = self.browse_table.focus()
        if not item: return
        mid = self.browse_table.item(item)['values'][0]
        conn = self.get_conn(); cur = conn.cursor()
        cur.execute("DELETE FROM watchlist WHERE movie_id=%s", (mid,))
        conn.commit(); conn.close(); messagebox.showinfo("Removed", "Deleted"); self.fetch_browse_data(self.current_page)
        self.load_recommendations()#update

    def show_movie_management(self):
        self.clear_window()
        top_frame = Frame(self.root, bg="#E2A82B")
        top_frame.place(x=0, y=35, width=1500, height=50)
        Button(top_frame, text='Back', bg='#B36420', fg='white', command=self.create_main_menu).place(x=1400, y=10, width=80)
    
   
        Manage_Frame = Frame(self.root, bg='white')
        Manage_Frame.place(x=1050, y=90, width=440, height=600)
    
        Label(Manage_Frame, text="Movie Management", bg='white', font=('monospace', 14, 'bold')).pack(pady=10)
    
    
        form_frame = Frame(Manage_Frame, bg='white')
        form_frame.pack(fill=BOTH, expand=True, padx=20)
    
        Label(form_frame, text="Title *", bg='white', font=('monospace', 10)).pack(anchor='w', pady=(5,0))
        self.entry_title = Entry(form_frame, bd=2, justify='left')
        self.entry_title.pack(fill=X, pady=2)
    
        Label(form_frame, text="Director *", bg='white', font=('monospace', 10)).pack(anchor='w', pady=(5,0))
        self.entry_director = Entry(form_frame, bd=2, justify='left')
        self.entry_director.pack(fill=X, pady=2)
    
        Label(form_frame, text="Year *", bg='white', font=('monospace', 10)).pack(anchor='w', pady=(5,0))
        self.entry_year = Entry(form_frame, bd=2, justify='left')
        self.entry_year.pack(fill=X, pady=2)
    
        Label(form_frame, text="Region *", bg='white', font=('monospace', 10)).pack(anchor='w', pady=(5,0))
        self.entry_region = Entry(form_frame, bd=2, justify='left')
        self.entry_region.pack(fill=X, pady=2)
    
        Label(form_frame, text="Genre *", bg='white', font=('monospace', 10)).pack(anchor='w', pady=(5,0))
        self.entry_genre = Entry(form_frame, bd=2, justify='left')
        self.entry_genre.pack(fill=X, pady=2)
    
        Label(form_frame, text="Rating (0-10)", bg='white', font=('monospace', 10)).pack(anchor='w', pady=(5,0))
        self.entry_rating = Entry(form_frame, bd=2, justify='left')
        self.entry_rating.pack(fill=X, pady=2)
    
        Label(form_frame, text="Description", bg='white', font=('monospace', 10)).pack(anchor='w', pady=(5,0))
        self.txt_description = Text(form_frame, height=5, bd=2, wrap='word')
        self.txt_description.pack(fill=X, pady=2)
    
    
        btn_frame = Frame(Manage_Frame, bg='white')
        btn_frame.pack(fill=X, padx=20, pady=10)
    
        Button(btn_frame, text="Add New Movie", bg='#2ECC71', fg='white', 
            font=('monospace', 11, 'bold'), command=self.add_movie).pack(fill=X, pady=3)
    
        Button(btn_frame, text="Update Selected", bg='#3498DB', fg='white', 
            font=('monospace', 11, 'bold'), command=self.update_movie).pack(fill=X, pady=3)
    
        Button(btn_frame, text="Delete Selected", bg='#E74C3C', fg='white', 
            font=('monospace', 11, 'bold'), command=self.delete_movie).pack(fill=X, pady=3)
    
        Button(btn_frame, text="Clear Form", bg='#95A5A6', fg='white', 
            font=('monospace', 11, 'bold'), command=self.clear_admin_form).pack(fill=X, pady=3)
    
    
        tbl_frame = Frame(self.root, bg='gray')
        tbl_frame.place(x=1, y=90, width=1040, height=600)
    
   
        scroll_x = Scrollbar(tbl_frame, orient='horizontal')
        scroll_y = Scrollbar(tbl_frame, orient='vertical')
    
        self.admin_table = ttk.Treeview(tbl_frame, 
                                        columns=('ID', 'Title', 'Director', 'Year', 'Region', 'Genre', 'Rating'),
                                        xscrollcommand=scroll_x.set,
                                        yscrollcommand=scroll_y.set,
                                        show='headings')
    
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_x.config(command=self.admin_table.xview)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_y.config(command=self.admin_table.yview)
    
    
        self.admin_table.heading('ID', text='ID')
        self.admin_table.column('ID', width=40)
        self.admin_table.heading('Title', text='Title')
        self.admin_table.column('Title', width=250)
        self.admin_table.heading('Director', text='Director')
        self.admin_table.column('Director', width=120)
        self.admin_table.heading('Year', text='Year')
        self.admin_table.column('Year', width=60)
        self.admin_table.heading('Region', text='Region')
        self.admin_table.column('Region', width=80)
        self.admin_table.heading('Genre', text='Genre')
        self.admin_table.column('Genre', width=80)
        self.admin_table.heading('Rating', text='Rating')
        self.admin_table.column('Rating', width=60)
    
        self.admin_table.pack(fill=BOTH, expand=True)
        self.admin_table.bind('<ButtonRelease-1>', self.on_admin_table_click)
    
        # Load data
        self.load_admin_movies()

    def load_admin_movies(self):
       """Load all movies into admin table"""
       for item in self.admin_table.get_children():
           self.admin_table.delete(item)
    
       conn = self.get_conn()
       cur = conn.cursor()
       cur.execute("""
       SELECT movie_id, title, director, year, region, genre, douban_rating 
       FROM movies 
       ORDER BY movie_id DESC
       """)
    
       for row in cur.fetchall():
           self.admin_table.insert('', 'end', values=row)
       conn.close()

    def on_admin_table_click(self, event):
        """Fill form when clicking on table row"""
        item = self.admin_table.focus()
        if not item:
          return
    
        values = self.admin_table.item(item)['values']
        movie_id = values[0]
    
        conn = self.get_conn()
        cur = conn.cursor()
        cur.execute("""
        SELECT title, director, year, region, genre, douban_rating, description 
        FROM movies 
        WHERE movie_id = %s
        """, (movie_id,))
    
        movie = cur.fetchone()
        conn.close()
    
        if movie:
          self.clear_admin_form()
          self.entry_title.insert(0, movie[0])
          self.entry_director.insert(0, movie[1])
          self.entry_year.insert(0, str(movie[2]))
          self.entry_region.insert(0, movie[3])
          self.entry_genre.insert(0, movie[4])
          self.entry_rating.insert(0, str(movie[5]) if movie[5] else '')
          self.txt_description.insert('1.0', movie[6] if movie[6] else '')

    def clear_admin_form(self):
        """Clear all form fields"""
        self.entry_title.delete(0, END)
        self.entry_director.delete(0, END)
        self.entry_year.delete(0, END)
        self.entry_region.delete(0, END)
        self.entry_genre.delete(0, END)
        self.entry_rating.delete(0, END)
        self.txt_description.delete('1.0', END)

    def add_movie(self):
        if not self.entry_title.get() or not self.entry_director.get():
            messagebox.showerror("Error", "Title and Director are required!")
            return
    
        try:
            conn = self.get_conn()
            cur = conn.cursor()
        
        
            director_name = self.entry_director.get().strip()
            cur.execute("SELECT director_id FROM directors WHERE name = %s", (director_name,))
            director_row = cur.fetchone()
        
            if director_row:
                director_id = director_row[0]
            else:
                cur.execute("INSERT INTO directors (name) VALUES (%s)", (director_name,))
                director_id = cur.lastrowid
        
        # Insert movie
            cur.execute("""
            INSERT INTO movies (title, director, director_id, year, region, genre, douban_rating, description)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
                self.entry_title.get().strip(),
                director_name,
                director_id,
                int(self.entry_year.get()) if self.entry_year.get() else None,
                self.entry_region.get().strip(),
                self.entry_genre.get().strip(),
                float(self.entry_rating.get()) if self.entry_rating.get() else None,
                self.txt_description.get('1.0', END).strip()
            ))
        
            conn.commit()
            conn.close()
        
            messagebox.showinfo("Success", "Movie added successfully!")
            self.clear_admin_form()
            self.load_admin_movies()
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add movie: {str(e)}")

    def update_movie(self):
        """Update selected movie"""
        item = self.admin_table.focus()
        if not item:
            messagebox.showerror("Error", "Please select a movie to update!")
            return
        
        movie_id = self.admin_table.item(item)['values'][0]
        
        if not self.entry_title.get() or not self.entry_director.get():
            messagebox.showerror("Error", "Title and Director are required!")
            return
        
        try:
            conn = self.get_conn()
            cur = conn.cursor()
            
            # Get or create director
            director_name = self.entry_director.get().strip()
            cur.execute("SELECT director_id FROM directors WHERE name = %s", (director_name,))
            director_row = cur.fetchone()
            
            if director_row:
                director_id = director_row[0]
            else:
                cur.execute("INSERT INTO directors (name) VALUES (%s)", (director_name,))
                director_id = cur.lastrowid
            
            # Update movie
            cur.execute("""
                UPDATE movies 
                SET title = %s, director = %s, director_id = %s, year = %s, 
                    region = %s, genre = %s, douban_rating = %s, description = %s
                WHERE movie_id = %s
            """, (
                self.entry_title.get().strip(),
                director_name,
                director_id,
                int(self.entry_year.get()) if self.entry_year.get() else None,
                self.entry_region.get().strip(),
                self.entry_genre.get().strip(),
                float(self.entry_rating.get()) if self.entry_rating.get() else None,
                self.txt_description.get('1.0', END).strip(),
                movie_id
            ))
            
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Success", "Movie updated successfully!")
            self.load_admin_movies()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update movie: {str(e)}")

    def delete_movie(self):
        """Delete selected movie"""
        item = self.admin_table.focus()
        if not item:
            messagebox.showerror("Error", "Please select a movie to delete!")
            return
        
        movie_id = self.admin_table.item(item)['values'][0]
        movie_title = self.admin_table.item(item)['values'][1]
        
        # Confirm deletion
        result = messagebox.askyesno(
            "Confirm Deletion", 
            f"Are you sure you want to delete:\n\n'{movie_title}'?\n\nThis will also remove all related watch history and watchlist entries."
        )
        
        if result:
            try:
                conn = self.get_conn()
                cur = conn.cursor()
                cur.execute("DELETE FROM movies WHERE movie_id = %s", (movie_id,))
                conn.commit()
                conn.close()
                
                messagebox.showinfo("Success", "Movie deleted successfully!")
                self.clear_admin_form()
                self.load_admin_movies()
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete movie: {str(e)}")

    # the common layout of browse view, watched view and To watch view
    def setup_common_layout(self, title_text, fetch_func):
        self.clear_window()
        self.current_page = 1
        self.current_view_title = title_text
        self.show_my_list_var.set(0)
        
        Search_Frame = Frame(self.root, bg="#E2A82B")
        Search_Frame.place(x=0, y=35, width=1050, height=50)

        Label(Search_Frame, text='Genre', bg='white').place(x=5, y=12)
        ttk.Combobox(Search_Frame, 
                             textvariable=self.selected_genre, 
                             values=['All', 'Drama', 'Action', 'Romance', 'Animation'],
                             width=8).place(x=50, y=12)
        
        Label(Search_Frame, 
              text='Region', 
              bg='white',
              width=6).place(x=130, y=12)
        Entry(Search_Frame, 
              textvariable=self.filter_region, 
              width=5, 
              bd=2).place(x=174, y=12)
        
        Label(Search_Frame, 
              text='Year', 
              bg='white').place(x=210, y=12)
        Entry(Search_Frame, 
              textvariable=self.filter_year, 
              width=5, bd=2).place(x=250, y=12)
        
        Label(Search_Frame, 
              text='Search', 
              bg='white').place(x=295, y=12)
        Entry(Search_Frame, textvariable=self.search_keyword, width=10, bd=2).place(x=348, y=12)

        search_btn = Button(Search_Frame, 
                            text='Filter', 
                            bg="#E2A82B", 
                            fg='white', 
                            command=lambda: fetch_func(1))
        search_btn.place(x=430, y=10, width=60, height=25)

        if title_text in ["My Watched History", "My ToWatchlist"]:
            cb_text = "Show Watched Only" if title_text == "My Watched History" else "Show Watchlist Only"
            Checkbutton(Search_Frame, text=cb_text, variable=self.show_my_list_var, bg='#E2A82B', fg='black', selectcolor='#E58B41', command=lambda: fetch_func(1)).place(x=500, y=10)
            
            Button(Search_Frame, text='Export CSV', bg="#259353", fg='white', command=self.export_data).place(x=650, y=10, width=80, height=25)

        Button(Search_Frame, 
               text='<', 
               command=lambda: self.change_page(-1)).place(x=900, y=10, width=30)
        self.page_lbl = Label(Search_Frame, text='1', bg="#E2A82B", fg='white')
        self.page_lbl.place(x=940, y=12)
        Button(Search_Frame, 
               text='>', 
               command=lambda: self.change_page(1)).place(x=970, y=10, width=30)
        
        Button(Search_Frame, text='Back', bg='#B36420', fg='white', command=self.create_main_menu).place(x=1012, y=10, width=40)

        Detail_Frame = Frame(self.root, bg='gray')
        Detail_Frame.place(x=1, y=90, width=1048, height=600)
        
        Scroll_X = Scrollbar(Detail_Frame, orient='horizontal')
        Scroll_Y = Scrollbar(Detail_Frame, orient='vertical')
        
        self.browse_table = ttk.Treeview(Detail_Frame, 
                                         columns=('ID', 'Title', 'Director', 'Year', 'Region', 'Genre', 'Rating', 'if you watched'),
                                         xscrollcommand=Scroll_X.set, yscrollcommand=Scroll_Y.set)
        
        self.browse_table.place(x=1, y=1, width=1030, height=580)
        Scroll_Y.pack(side=RIGHT, fill=Y); Scroll_Y.config(command=self.browse_table.yview)
        Scroll_X.pack(side=BOTTOM, fill=X); Scroll_X.config(command=self.browse_table.xview)

        self.browse_table['show'] = 'headings'
        cols = {'ID':40, 'Title':200, 'Director':120, 'Year':50, 'Region':60, 'Genre':70, 'Rating':50, 'if you watched':100}
        for c, w in cols.items():
            self.browse_table.heading(c, text=c)
            self.browse_table.column(c, width=w)
        self.browse_table.bind('<ButtonRelease-1>', self.on_table_click)

        self.Manage_Frame = Frame(self.root, bg='white')
        self.Manage_Frame.place(x=1050, y=35, width=440, height=650)
        
        self.lbl_det_title, self.lbl_det_info, self.lbl_det_status, self.lbl_det_actors, self.txt_det_desc = self.setup_right_details(self.Manage_Frame)
        Label(self.Manage_Frame, text=" ", bg='white').pack()

    def fetch_browse_data(self, page):
        self.current_page = page
        self.page_lbl.config(text=f"{page}")
        for item in self.browse_table.get_children(): self.browse_table.delete(item)
        
        conn = self.get_conn(); cur = conn.cursor()
        
        sql = "SELECT m.movie_id, m.title, m.director, m.year, m.region, m.genre, m.douban_rating FROM movies m"
        
        if self.show_my_list_var.get() == 1:
            if self.current_view_title == "My Watched History":
                sql += " JOIN watch_history w ON m.movie_id = w.movie_id"
            elif self.current_view_title == "My ToWatchlist":
                sql += " JOIN watchlist w ON m.movie_id = w.movie_id"
        
        sql += " WHERE 1=1"
        
        params = []
        if self.selected_genre.get() != 'All': sql += " AND m.genre=%s"; params.append(self.selected_genre.get())
        if self.filter_region.get(): sql += " AND m.region LIKE %s"; params.append(f"%{self.filter_region.get()}%")
        if self.filter_year.get(): sql += " AND m.year=%s"; params.append(self.filter_year.get())
        if self.search_keyword.get(): sql += " AND m.title LIKE %s"; params.append(f"%{self.search_keyword.get()}%")
        
        sql += " ORDER BY m.douban_rating DESC LIMIT 50 OFFSET %s"
        params.append((page-1)*50)
        
        cur.execute(sql, tuple(params))

        for row in cur.fetchall():
            mid = row[0]
            cur.execute("SELECT history_id FROM watch_history WHERE movie_id=%s", (mid,))
            is_watched = cur.fetchone()
            cur.execute("SELECT watchlist_id FROM watchlist WHERE movie_id=%s", (mid,))
            is_wanted = cur.fetchone()
            status = "Watched" if is_watched else ("Plan" if is_wanted else "No")
            self.browse_table.insert('', 'end', values=row + (status,))
        conn.close()

    def export_data(self):
        conn = self.get_conn(); cur = conn.cursor()
        
        if self.current_view_title == "My Watched History":
            sql = "SELECT m.title, m.director, m.year, w.watch_date, w.user_rating, w.review FROM movies m JOIN watch_history w ON m.movie_id = w.movie_id"
            filename = "my_watched_history.csv"
            headers = ["Title", "Director", "Year", "Date Watched", "My Rating", "Review"]
        elif self.current_view_title == "My ToWatchlist":
            sql = "SELECT m.title, m.director, m.year, w.priority, w.added_date FROM movies m JOIN watchlist w ON m.movie_id = w.movie_id"
            filename = "my_to_watchlist.csv"
            headers = ["Title", "Director", "Year", "Priority", "Date Added"]
        else:
            conn.close(); return

        cur.execute(sql)
        rows = cur.fetchall()
        conn.close()

        if not rows:
            messagebox.showinfo("Info", "No records found to export")
            return

        f = filedialog.asksaveasfilename(initialfile=filename, defaultextension=".csv", filetypes=[("CSV Files","*.csv")])
        if f:
            try:
                with open(f, 'w', newline='', encoding='utf-8') as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(headers)
                    writer.writerows(rows)
                messagebox.showinfo("Success", "Export Successful!")
            except Exception as e:
                messagebox.showerror("Error", f"Could not save file: {e}")

    def change_page(self, d):
        if self.current_page + d > 0: self.fetch_browse_data(self.current_page + d)

    def on_table_click(self, event):
        item = self.browse_table.focus()
        if not item: return
        mid = self.browse_table.item(item)['values'][0]
        if self.current_view_title == "Browse Movies": self.on_browse_select(mid)
        elif self.current_view_title == "My Watched History": self.on_history_select(mid)
        elif self.current_view_title == "My ToWatchlist": self.on_watchlist_select(mid)

    def clear_window(self):
        for widget in self.root.winfo_children():
            if isinstance(widget, Label) and widget.cget('text') == 'Movie Information System': continue
            widget.destroy()

if __name__ == '__main__':
    root = Tk()
    app = MovieSystem(root)
    root.mainloop()