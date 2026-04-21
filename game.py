import tkinter as tk
from tkinter import messagebox
from constants import (
    TILE_SIZE, WINDOW_WIDTH, WINDOW_HEIGHT,
    WALL, GROUND, KEY, CHEST, TRAP, EXIT, OPENED_CHEST,
    COLORS, INITIAL_HEALTH, TRAP_DAMAGE, GAME_TITLE
)
from levels import get_level, TOTAL_LEVELS
from data_manager import data_manager


class Game:
    def __init__(self, master, on_return_main):
        self.master = master
        self.on_return_main = on_return_main
        self.current_level_id = 1
        
        self.player_row = 0
        self.player_col = 0
        self.health = INITIAL_HEALTH
        self.steps = 0
        self.has_key = False
        self.has_opened_chest = False
        self.is_paused = False
        self.game_over = False
        
        self.current_level = None
        self.map_data = None
        
        self._setup_ui()
        self._bind_keys()
    
    def _setup_ui(self):
        self.main_frame = tk.Frame(self.master, bg='#2C3E50')
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        self.top_frame = tk.Frame(self.main_frame, bg='#34495E', height=60)
        self.top_frame.pack(fill=tk.X, side=tk.TOP)
        self.top_frame.pack_propagate(False)
        
        self.status_frame = tk.Frame(self.top_frame, bg='#34495E')
        self.status_frame.pack(side=tk.LEFT, padx=20)
        
        self.level_label = tk.Label(
            self.status_frame, text='', font=('Microsoft YaHei UI', 14, 'bold'),
            bg='#34495E', fg='#ECF0F1'
        )
        self.level_label.pack(side=tk.LEFT, padx=10)
        
        self.health_label = tk.Label(
            self.status_frame, text='', font=('Microsoft YaHei UI', 14),
            bg='#34495E', fg='#E74C3C'
        )
        self.health_label.pack(side=tk.LEFT, padx=10)
        
        self.steps_label = tk.Label(
            self.status_frame, text='', font=('Microsoft YaHei UI', 14),
            bg='#34495E', fg='#3498DB'
        )
        self.steps_label.pack(side=tk.LEFT, padx=10)
        
        self.key_label = tk.Label(
            self.status_frame, text='', font=('Microsoft YaHei UI', 14),
            bg='#34495E', fg='#F1C40F'
        )
        self.key_label.pack(side=tk.LEFT, padx=10)
        
        self.control_frame = tk.Frame(self.top_frame, bg='#34495E')
        self.control_frame.pack(side=tk.RIGHT, padx=10)
        
        self.restart_btn = tk.Button(
            self.control_frame, text='重新开始', font=('Microsoft YaHei UI', 11),
            bg='#E67E22', fg='white', relief=tk.FLAT, padx=15, pady=5,
            cursor='hand2', command=self.restart_level
        )
        self.restart_btn.pack(side=tk.LEFT, padx=5)
        
        self.pause_btn = tk.Button(
            self.control_frame, text='暂停', font=('Microsoft YaHei UI', 11),
            bg='#9B59B6', fg='white', relief=tk.FLAT, padx=15, pady=5,
            cursor='hand2', command=self.toggle_pause
        )
        self.pause_btn.pack(side=tk.LEFT, padx=5)
        
        self.menu_btn = tk.Button(
            self.control_frame, text='返回主菜单', font=('Microsoft YaHei UI', 11),
            bg='#95A5A6', fg='white', relief=tk.FLAT, padx=15, pady=5,
            cursor='hand2', command=self.return_to_main
        )
        self.menu_btn.pack(side=tk.LEFT, padx=5)
        
        self.game_frame = tk.Frame(self.main_frame, bg='#2C3E50')
        self.game_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.canvas = tk.Canvas(
            self.game_frame, bg='#34495E', highlightthickness=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
        
        self.pause_overlay = tk.Frame(self.game_frame, bg='#2C3E50')
        
        self.pause_label = tk.Label(
            self.pause_overlay, text='游戏已暂停', font=('Microsoft YaHei UI', 24, 'bold'),
            bg='#2C3E50', fg='#ECF0F1'
        )
        self.pause_label.pack(pady=20)
        
        self.resume_btn = tk.Button(
            self.pause_overlay, text='继续游戏', font=('Microsoft YaHei UI', 14),
            bg='#27AE60', fg='white', relief=tk.FLAT, padx=30, pady=10,
            cursor='hand2', command=self.toggle_pause
        )
        self.resume_btn.pack(pady=10)
        
        self.restart_pause_btn = tk.Button(
            self.pause_overlay, text='重新开始', font=('Microsoft YaHei UI', 14),
            bg='#E67E22', fg='white', relief=tk.FLAT, padx=30, pady=10,
            cursor='hand2', command=self.restart_level
        )
        self.restart_pause_btn.pack(pady=10)
        
        self.menu_pause_btn = tk.Button(
            self.pause_overlay, text='返回主菜单', font=('Microsoft YaHei UI', 14),
            bg='#95A5A6', fg='white', relief=tk.FLAT, padx=30, pady=10,
            cursor='hand2', command=self.return_to_main
        )
        self.menu_pause_btn.pack(pady=10)
    
    def _bind_keys(self):
        self.master.bind('<Up>', lambda e: self._move_player(0, -1))
        self.master.bind('<Down>', lambda e: self._move_player(0, 1))
        self.master.bind('<Left>', lambda e: self._move_player(-1, 0))
        self.master.bind('<Right>', lambda e: self._move_player(1, 0))
        self.master.bind('<w>', lambda e: self._move_player(0, -1))
        self.master.bind('<s>', lambda e: self._move_player(0, 1))
        self.master.bind('<a>', lambda e: self._move_player(-1, 0))
        self.master.bind('<d>', lambda e: self._move_player(1, 0))
        self.master.bind('<W>', lambda e: self._move_player(0, -1))
        self.master.bind('<S>', lambda e: self._move_player(0, 1))
        self.master.bind('<A>', lambda e: self._move_player(-1, 0))
        self.master.bind('<D>', lambda e: self._move_player(1, 0))
        self.master.bind('<p>', lambda e: self.toggle_pause())
        self.master.bind('<P>', lambda e: self.toggle_pause())
        self.master.bind('<r>', lambda e: self.restart_level())
        self.master.bind('<R>', lambda e: self.restart_level())
        self.master.bind('<Escape>', lambda e: self.return_to_main())
    
    def _unbind_keys(self):
        keys = ['<Up>', '<Down>', '<Left>', '<Right>', '<w>', '<s>', '<a>', '<d>',
                '<W>', '<S>', '<A>', '<D>', '<p>', '<P>', '<r>', '<R>', '<Escape>']
        for key in keys:
            self.master.unbind(key)
    
    def start_level(self, level_id):
        self.current_level_id = level_id
        self.current_level = get_level(level_id)
        
        if not self.current_level:
            messagebox.showerror('错误', '关卡不存在！')
            self.return_to_main()
            return
        
        self.health = INITIAL_HEALTH
        self.steps = 0
        self.has_key = False
        self.has_opened_chest = False
        self.is_paused = False
        self.game_over = False
        self.pause_overlay.place_forget()
        
        self.map_data = self.current_level.clone_map()
        
        self.player_row, self.player_col = self.current_level.player_start
        
        self._update_status_labels()
        self._draw_map()
    
    def _update_status_labels(self):
        self.level_label.config(text=f'{self.current_level.name}')
        
        hearts = '❤️' * self.health + '🖤' * (INITIAL_HEALTH - self.health)
        self.health_label.config(text=f'血量: {hearts}')
        
        self.steps_label.config(text=f'步数: {self.steps}')
        
        key_text = '🔑 已获得' if self.has_key else '🔑 未获得'
        self.key_label.config(text=key_text)
        
        if self.is_paused:
            self.pause_btn.config(text='继续')
        else:
            self.pause_btn.config(text='暂停')
    
    def _draw_map(self):
        self.canvas.delete('all')
        
        if not self.current_level:
            return
        
        total_width = self.current_level.cols * TILE_SIZE
        total_height = self.current_level.rows * TILE_SIZE
        
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width < 100:
            game_frame_width = self.game_frame.winfo_width()
            canvas_width = game_frame_width - 40 if game_frame_width > 100 else total_width
        if canvas_height < 100:
            game_frame_height = self.game_frame.winfo_height()
            canvas_height = game_frame_height - 40 if game_frame_height > 100 else total_height
        
        canvas_width = max(canvas_width, total_width)
        canvas_height = max(canvas_height, total_height)
        
        scale = min(canvas_width / total_width, canvas_height / total_height, 1.0)
        actual_tile_size = max(int(TILE_SIZE * scale), 20)
        
        offset_x = (canvas_width - self.current_level.cols * actual_tile_size) // 2
        offset_y = (canvas_height - self.current_level.rows * actual_tile_size) // 2
        
        for row in range(self.current_level.rows):
            for col in range(self.current_level.cols):
                tile = self.map_data[row][col]
                x1 = offset_x + col * actual_tile_size
                y1 = offset_y + row * actual_tile_size
                x2 = x1 + actual_tile_size
                y2 = y1 + actual_tile_size
                
                color = COLORS.get(tile, COLORS[GROUND])
                
                if tile == WALL:
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2, fill=color, outline='#333333', width=1
                    )
                    self.canvas.create_line(x1+2, y1+2, x2-2, y2-2, fill='#3A3A3A', width=1)
                    self.canvas.create_line(x2-2, y1+2, x1+2, y2-2, fill='#3A3A3A', width=1)
                else:
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2, fill=color, outline='#CCCCCC', width=1
                    )
                
                if tile == KEY:
                    cx = (x1 + x2) // 2
                    cy = (y1 + y2) // 2
                    r = actual_tile_size // 4
                    self.canvas.create_oval(cx-r, cy-r, cx+r, cy+r, fill='#FFD700', outline='#B8860B', width=2)
                    self.canvas.create_text(cx, cy, text='🔑', font=('Arial', int(actual_tile_size/3)))
                
                elif tile == CHEST:
                    cx = (x1 + x2) // 2
                    cy = (y1 + y2) // 2
                    self.canvas.create_text(cx, cy, text='📦', font=('Arial', int(actual_tile_size/2.5)))
                
                elif tile == OPENED_CHEST:
                    cx = (x1 + x2) // 2
                    cy = (y1 + y2) // 2
                    self.canvas.create_text(cx, cy, text='📭', font=('Arial', int(actual_tile_size/2.5)))
                
                elif tile == TRAP:
                    cx = (x1 + x2) // 2
                    cy = (y1 + y2) // 2
                    self.canvas.create_text(cx, cy, text='⚠️', font=('Arial', int(actual_tile_size/2.5)))
                
                elif tile == EXIT:
                    cx = (x1 + x2) // 2
                    cy = (y1 + y2) // 2
                    self.canvas.create_text(cx, cy, text='🚪', font=('Arial', int(actual_tile_size/2.5)))
        
        px1 = offset_x + self.player_col * actual_tile_size
        py1 = offset_y + self.player_row * actual_tile_size
        px2 = px1 + actual_tile_size
        py2 = py1 + actual_tile_size
        
        pcx = (px1 + px2) // 2
        pcy = (py1 + py2) // 2
        pr = actual_tile_size // 3
        
        self.canvas.create_oval(pcx-pr, pcy-pr, pcx+pr, pcy+pr, fill='#4169E1', outline='#1E3A8A', width=2)
        self.canvas.create_text(pcx, pcy, text='🧑', font=('Arial', int(actual_tile_size/2.5)))
    
    def _move_player(self, dx, dy):
        if self.is_paused or self.game_over:
            return
        
        new_col = self.player_col + dx
        new_row = self.player_row + dy
        
        if not self._can_move_to(new_row, new_col):
            return
        
        self.player_row = new_row
        self.player_col = new_col
        self.steps += 1
        
        self._check_current_tile()
        
        self._update_status_labels()
        self._draw_map()
    
    def _can_move_to(self, row, col):
        tile = self.current_level.get_tile(row, col)
        return tile != WALL
    
    def _check_current_tile(self):
        tile = self.map_data[self.player_row][self.player_col]
        
        if tile == KEY:
            self.has_key = True
            self.map_data[self.player_row][self.player_col] = GROUND
            self._show_message('🎊 恭喜！', '你获得了钥匙！现在去找宝箱吧！')
        
        elif tile == CHEST:
            if self.has_key:
                self.has_opened_chest = True
                self.map_data[self.player_row][self.player_col] = OPENED_CHEST
                self._show_message('📦 宝箱打开！', '宝箱已打开！现在快去出口吧！')
            else:
                self._show_message('🔒 宝箱锁着', '你需要先找到钥匙才能打开宝箱！')
        
        elif tile == TRAP:
            self.health -= TRAP_DAMAGE
            self.map_data[self.player_row][self.player_col] = GROUND
            
            if self.health <= 0:
                self.game_over = True
                self._show_message('💀 游戏失败', '你踩到了陷阱，血量耗尽了！')
            else:
                self._show_message('⚠️ 踩到陷阱！', f'你踩到了陷阱！剩余血量: {self.health}')
        
        elif tile == EXIT:
            if self.has_key and self.has_opened_chest:
                self.game_over = True
                self._handle_win()
            else:
                if not self.has_key:
                    self._show_message('🚪 出口锁住', '你还没有拿到钥匙！先去找钥匙吧！')
                elif not self.has_opened_chest:
                    self._show_message('🚪 出口锁住', '你还没有打开宝箱！先去打开宝箱吧！')
    
    def _show_message(self, title, message):
        messagebox.showinfo(title, message)
    
    def _handle_win(self):
        is_new_record = data_manager.update_best_steps(self.current_level_id, self.steps)
        best_steps = data_manager.get_best_steps(self.current_level_id)
        
        if self.current_level_id < TOTAL_LEVELS:
            data_manager.set_unlocked_level(self.current_level_id + 1)
        
        record_msg = '🎉 新纪录！' if is_new_record else ''
        msg = f'恭喜你通关了 {self.current_level.name}！\n\n'
        msg += f'本关步数: {self.steps} 步\n'
        if best_steps:
            msg += f'历史最少: {best_steps} 步 {record_msg}\n'
        
        if self.current_level_id < TOTAL_LEVELS:
            next_level = self.current_level_id + 1
            msg += f'\n已解锁第 {next_level} 关！'
        
        result = messagebox.askyesno('🎉 通关成功！', msg + '\n\n是否进入下一关？')
        
        if result and self.current_level_id < TOTAL_LEVELS:
            self.start_level(self.current_level_id + 1)
        else:
            self.return_to_main()
    
    def toggle_pause(self):
        if self.game_over:
            return
        
        self.is_paused = not self.is_paused
        
        if self.is_paused:
            self.pause_overlay.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        else:
            self.pause_overlay.place_forget()
        
        self._update_status_labels()
    
    def restart_level(self):
        if self.is_paused:
            self.is_paused = False
            self.pause_overlay.place_forget()
        self.start_level(self.current_level_id)
    
    def return_to_main(self):
        self._unbind_keys()
        self.main_frame.destroy()
        self.on_return_main()
    
    def show(self):
        self.main_frame.pack(fill=tk.BOTH, expand=True)
