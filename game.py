import tkinter as tk
from tkinter import messagebox
from constants import (
    TILE_SIZE, WINDOW_WIDTH, WINDOW_HEIGHT,
    WALL, GROUND, KEY, CHEST, TRAP, EXIT, OPENED_CHEST,
    MAP_COLORS, INITIAL_HEALTH, TRAP_DAMAGE, GAME_TITLE,
    theme
)
from levels import get_level, TOTAL_LEVELS
from data_manager import data_manager


class StyleButton(tk.Frame):
    def __init__(self, parent, text, command, style='primary', **kwargs):
        super().__init__(parent, bg=theme.BG_MEDIUM)
        
        self.style = style
        self.command = command
        self.is_hover = False
        self.is_active = False
        
        self._setup_colors()
        
        self.button = tk.Label(
            self, text=text, font=theme.FONT_BUTTON_SMALL,
            fg=theme.BUTTON_TEXT, bg=self.bg_normal,
            padx=theme.PADDING_LG, pady=theme.PADDING_SM,
            cursor='hand2', anchor='center'
        )
        self.button.pack(fill=tk.BOTH, expand=True)
        
        self.button.bind('<Enter>', self._on_enter)
        self.button.bind('<Leave>', self._on_leave)
        self.button.bind('<Button-1>', self._on_click)
        self.button.bind('<ButtonRelease-1>', self._on_release)
    
    def _setup_colors(self):
        if self.style == 'primary':
            self.bg_normal = theme.BUTTON_PRIMARY
            self.bg_hover = theme.BUTTON_PRIMARY_HOVER
            self.bg_active = theme.BUTTON_PRIMARY_ACTIVE
        elif self.style == 'secondary':
            self.bg_normal = theme.BUTTON_SECONDARY
            self.bg_hover = theme.BUTTON_SECONDARY_HOVER
            self.bg_active = theme.BUTTON_SECONDARY_ACTIVE
        elif self.style == 'success':
            self.bg_normal = theme.BUTTON_SUCCESS
            self.bg_hover = theme.BUTTON_SUCCESS_HOVER
            self.bg_active = theme.BUTTON_SUCCESS_ACTIVE
        elif self.style == 'warning':
            self.bg_normal = theme.BUTTON_WARNING
            self.bg_hover = theme.BUTTON_WARNING_HOVER
            self.bg_active = theme.BUTTON_WARNING_ACTIVE
        else:
            self.bg_normal = theme.BUTTON_NEUTRAL
            self.bg_hover = theme.BUTTON_NEUTRAL_HOVER
            self.bg_active = theme.BUTTON_NEUTRAL_ACTIVE
    
    def _update_color(self):
        if self.is_active:
            self.button.config(bg=self.bg_active)
        elif self.is_hover:
            self.button.config(bg=self.bg_hover)
        else:
            self.button.config(bg=self.bg_normal)
    
    def _on_enter(self, event):
        self.is_hover = True
        self._update_color()
    
    def _on_leave(self, event):
        self.is_hover = False
        self.is_active = False
        self._update_color()
    
    def _on_click(self, event):
        self.is_active = True
        self._update_color()
    
    def _on_release(self, event):
        self.is_active = False
        self._update_color()
        if self.command:
            self.command()
    
    def config(self, **kwargs):
        if 'text' in kwargs:
            self.button.config(text=kwargs['text'])
        if 'state' in kwargs:
            state = kwargs['state']
            if state == tk.DISABLED:
                self.button.config(state=tk.DISABLED, bg=theme.BUTTON_NEUTRAL)
            else:
                self.button.config(state=tk.NORMAL)
                self._update_color()


class StatusCard(tk.Frame):
    def __init__(self, parent, icon_text='', label_text='', accent_color=None, **kwargs):
        super().__init__(parent, bg=theme.BG_CARD, **kwargs)
        
        self.accent_color = accent_color or theme.TEXT_SECONDARY
        self._setup_ui(icon_text, label_text)
    
    def _setup_ui(self, icon_text, label_text):
        self.config(highlightbackground=theme.BORDER_LIGHT, highlightthickness=1)
        
        inner_frame = tk.Frame(self, bg=theme.BG_CARD)
        inner_frame.pack(fill=tk.BOTH, expand=True, padx=theme.PADDING_MD, pady=theme.PADDING_SM)
        
        self.icon_label = tk.Label(
            inner_frame, text=icon_text, font=('Arial', 20),
            bg=theme.BG_CARD, fg=self.accent_color
        )
        self.icon_label.pack(side=tk.LEFT, padx=(0, theme.PADDING_SM))
        
        self.text_label = tk.Label(
            inner_frame, text=label_text, font=theme.FONT_BODY,
            bg=theme.BG_CARD, fg=theme.TEXT_PRIMARY
        )
        self.text_label.pack(side=tk.LEFT)
    
    def update(self, text=None, icon_text=None):
        if text:
            self.text_label.config(text=text)
        if icon_text:
            self.icon_label.config(text=icon_text)


class HealthCard(tk.Frame):
    def __init__(self, parent, max_health=INITIAL_HEALTH, **kwargs):
        super().__init__(parent, bg=theme.BG_CARD, **kwargs)
        
        self.max_health = max_health
        self.current_health = max_health
        self._setup_ui()
    
    def _setup_ui(self):
        self.config(highlightbackground=theme.BORDER_LIGHT, highlightthickness=1)
        
        inner_frame = tk.Frame(self, bg=theme.BG_CARD)
        inner_frame.pack(fill=tk.BOTH, expand=True, padx=theme.PADDING_MD, pady=theme.PADDING_SM)
        
        icon_label = tk.Label(
            inner_frame, text='❤️', font=('Arial', 20),
            bg=theme.BG_CARD
        )
        icon_label.pack(side=tk.LEFT, padx=(0, theme.PADDING_SM))
        
        self.hearts_frame = tk.Frame(inner_frame, bg=theme.BG_CARD)
        self.hearts_frame.pack(side=tk.LEFT)
        
        self.heart_labels = []
        for i in range(self.max_health):
            heart = tk.Label(
                self.hearts_frame, text='●', font=('Arial', 16),
                bg=theme.BG_CARD, fg=theme.DANGER
            )
            heart.pack(side=tk.LEFT, padx=1)
            self.heart_labels.append(heart)
    
    def update_health(self, health):
        self.current_health = health
        for i, heart in enumerate(self.heart_labels):
            if i < health:
                heart.config(fg=theme.DANGER, text='●')
            else:
                heart.config(fg=theme.TEXT_MUTED, text='○')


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
        self.main_frame = tk.Frame(self.master, bg=theme.BG_DARK)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        top_spacer = tk.Frame(self.main_frame, bg=theme.BG_DARK, height=12)
        top_spacer.pack(side=tk.TOP)
        
        self._create_hud_bar()
        
        self._create_game_area()
        
        self._create_bottom_bar()
        
        self._create_pause_overlay()
    
    def _create_hud_bar(self):
        self.hud_frame = tk.Frame(self.main_frame, bg=theme.BG_MEDIUM, height=theme.HUD_HEIGHT)
        self.hud_frame.pack(fill=tk.X, side=tk.TOP)
        self.hud_frame.pack_propagate(False)
        
        self.hud_frame.config(highlightbackground=theme.BORDER_MEDIUM, highlightthickness=0)
        
        separator = tk.Frame(self.main_frame, bg=theme.BORDER_LIGHT, height=1)
        separator.pack(fill=tk.X, side=tk.TOP)
        
        left_frame = tk.Frame(self.hud_frame, bg=theme.BG_MEDIUM)
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=theme.PADDING_2XL)
        
        level_icon = tk.Label(
            left_frame, text='🏰', font=('Arial', 24),
            bg=theme.BG_MEDIUM
        )
        level_icon.pack(side=tk.LEFT, padx=(0, theme.PADDING_SM))
        
        self.level_label = tk.Label(
            left_frame, text='关卡', font=theme.FONT_TITLE,
            bg=theme.BG_MEDIUM, fg=theme.TEXT_PRIMARY
        )
        self.level_label.pack(side=tk.LEFT)
        
        center_frame = tk.Frame(self.hud_frame, bg=theme.BG_MEDIUM)
        center_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        status_container = tk.Frame(center_frame, bg=theme.BG_MEDIUM)
        status_container.pack()
        
        self.health_card = HealthCard(status_container, max_health=INITIAL_HEALTH)
        self.health_card.pack(side=tk.LEFT, padx=theme.PADDING_SM)
        
        self.steps_card = StatusCard(
            status_container, icon_text='👣', label_text='步数: 0',
            accent_color=theme.INFO
        )
        self.steps_card.pack(side=tk.LEFT, padx=theme.PADDING_SM)
        
        self.key_card = StatusCard(
            status_container, icon_text='🔐', label_text='未获得',
            accent_color=theme.WARNING
        )
        self.key_card.pack(side=tk.LEFT, padx=theme.PADDING_SM)
        
        right_frame = tk.Frame(self.hud_frame, bg=theme.BG_MEDIUM)
        right_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=theme.PADDING_2XL)
        
        self.restart_btn = StyleButton(
            right_frame, text='重新开始',
            style='warning', command=self.restart_level
        )
        self.restart_btn.pack(side=tk.LEFT, padx=theme.PADDING_SM)
        
        self.pause_btn = StyleButton(
            right_frame, text='暂停',
            style='secondary', command=self.toggle_pause
        )
        self.pause_btn.pack(side=tk.LEFT, padx=theme.PADDING_SM)
        
        self.menu_btn = StyleButton(
            right_frame, text='返回菜单',
            style='neutral', command=self.return_to_main
        )
        self.menu_btn.pack(side=tk.LEFT, padx=theme.PADDING_SM)
    
    def _create_game_area(self):
        self.game_outer = tk.Frame(self.main_frame, bg=theme.BG_DARK)
        self.game_outer.pack(fill=tk.BOTH, expand=True, padx=theme.PADDING_XL, pady=(theme.PADDING_2XL, theme.PADDING_LG))
        
        self.stage_frame = tk.Frame(self.game_outer, bg=theme.BG_CARD)
        self.stage_frame.pack(fill=tk.BOTH, expand=True)
        
        self.stage_frame.config(
            highlightbackground=theme.BORDER_MEDIUM,
            highlightthickness=2
        )
        
        self.canvas_frame = tk.Frame(self.stage_frame, bg=theme.BG_CARD)
        self.canvas_frame.pack(fill=tk.BOTH, expand=True, padx=theme.PADDING_LG, pady=theme.PADDING_LG)
        
        self.canvas = tk.Canvas(
            self.canvas_frame, bg=theme.BG_MEDIUM,
            highlightthickness=0, bd=0
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)
    
    def _create_bottom_bar(self):
        self.bottom_frame = tk.Frame(self.main_frame, bg=theme.BG_MEDIUM, height=theme.BOTTOM_BAR_HEIGHT)
        self.bottom_frame.pack(fill=tk.X, side=tk.BOTTOM)
        self.bottom_frame.pack_propagate(False)
        
        separator = tk.Frame(self.main_frame, bg=theme.BORDER_LIGHT, height=1)
        separator.pack(fill=tk.X, side=tk.BOTTOM, before=self.bottom_frame)
        
        inner_frame = tk.Frame(self.bottom_frame, bg=theme.BG_MEDIUM)
        inner_frame.pack(fill=tk.BOTH, expand=True)
        
        hint_icon = tk.Label(
            inner_frame, text='📋', font=('Arial', 20),
            bg=theme.BG_MEDIUM
        )
        hint_icon.pack(side=tk.LEFT, padx=(theme.PADDING_2XL, theme.PADDING_SM))
        
        self.objective_label = tk.Label(
            inner_frame, text='当前目标：寻找钥匙 → 打开宝箱 → 到达出口',
            font=theme.FONT_BODY, bg=theme.BG_MEDIUM, fg=theme.TEXT_SECONDARY
        )
        self.objective_label.pack(side=tk.LEFT)
        
        shortcut_frame = tk.Frame(self.bottom_frame, bg=theme.BG_MEDIUM)
        shortcut_frame.pack(side=tk.RIGHT, padx=theme.PADDING_2XL)
        
        shortcut_label = tk.Label(
            shortcut_frame, text='移动: ↑↓←→ | 暂停: P | 重开: R | 返回: ESC',
            font=theme.FONT_SMALL, bg=theme.BG_MEDIUM, fg=theme.TEXT_MUTED
        )
        shortcut_label.pack()
    
    def _create_pause_overlay(self):
        self.pause_overlay = tk.Frame(self.main_frame, bg=theme.BG_DARK)
        
        self.pause_overlay.place(relwidth=1, relheight=1)
        self.pause_overlay.lower()
        
        self.pause_overlay.configure(bg=theme.BG_DARK)
        
        inner_container = tk.Frame(self.pause_overlay, bg=theme.BG_DARK)
        inner_container.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        
        overlay_card = tk.Frame(inner_container, bg=theme.BG_CARD)
        overlay_card.pack()
        
        overlay_card.config(
            highlightbackground=theme.BORDER_MEDIUM,
            highlightthickness=2
        )
        
        card_content = tk.Frame(overlay_card, bg=theme.BG_CARD)
        card_content.pack(padx=theme.PADDING_2XL, pady=theme.PADDING_2XL)
        
        pause_icon = tk.Label(
            card_content, text='⏸', font=('Arial', 48),
            bg=theme.BG_CARD, fg=theme.WARNING
        )
        pause_icon.pack(pady=(0, theme.PADDING_MD))
        
        pause_title = tk.Label(
            card_content, text='游戏已暂停',
            font=theme.FONT_H2, bg=theme.BG_CARD, fg=theme.TEXT_PRIMARY
        )
        pause_title.pack(pady=(0, theme.PADDING_SM))
        
        pause_subtitle = tk.Label(
            card_content, text='按 P 键或点击继续按钮恢复游戏',
            font=theme.FONT_SMALL, bg=theme.BG_CARD, fg=theme.TEXT_MUTED
        )
        pause_subtitle.pack(pady=(0, theme.PADDING_2XL))
        
        buttons_frame = tk.Frame(card_content, bg=theme.BG_CARD)
        buttons_frame.pack()
        
        self.resume_overlay_btn = StyleButton(
            buttons_frame, text='继续游戏',
            style='success', command=self.toggle_pause
        )
        self.resume_overlay_btn.pack(side=tk.LEFT, padx=theme.PADDING_SM)
        
        self.restart_overlay_btn = StyleButton(
            buttons_frame, text='重新开始',
            style='warning', command=self.restart_level
        )
        self.restart_overlay_btn.pack(side=tk.LEFT, padx=theme.PADDING_SM)
        
        self.menu_overlay_btn = StyleButton(
            buttons_frame, text='返回菜单',
            style='neutral', command=self.return_to_main
        )
        self.menu_overlay_btn.pack(side=tk.LEFT, padx=theme.PADDING_SM)
    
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
        
        self._hide_pause_overlay()
        
        self.map_data = self.current_level.clone_map()
        
        self.player_row, self.player_col = self.current_level.player_start
        
        self._update_status_labels()
        
        self.master.update()
        
        self._draw_map()
    
    def _update_status_labels(self):
        self.level_label.config(text=f'{self.current_level.name}')
        
        self.health_card.update_health(self.health)
        
        self.steps_card.update(text=f'步数: {self.steps}')
        
        if self.has_key:
            self.key_card.update(icon_text='🔑', text='已获得')
        else:
            self.key_card.update(icon_text='🔐', text='未获得')
        
        self._update_objective()
        
        if self.is_paused:
            self.pause_btn.config(text='继续')
        else:
            self.pause_btn.config(text='暂停')
    
    def _update_objective(self):
        if not self.has_key:
            objective = '当前目标：🔑 寻找钥匙'
        elif not self.has_opened_chest:
            objective = '当前目标：📦 打开宝箱'
        else:
            objective = '当前目标：🚪 到达出口'
        
        self.objective_label.config(text=objective)
    
    def _draw_map(self):
        self.canvas.delete('all')
        
        if not self.current_level:
            return
        
        total_width = self.current_level.cols * TILE_SIZE
        total_height = self.current_level.rows * TILE_SIZE
        
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width < 100:
            canvas_frame_width = self.canvas_frame.winfo_width()
            canvas_width = canvas_frame_width - theme.PADDING_LG * 2 if canvas_frame_width > 100 else total_width
        if canvas_height < 100:
            canvas_frame_height = self.canvas_frame.winfo_height()
            canvas_height = canvas_frame_height - theme.PADDING_LG * 2 if canvas_frame_height > 100 else total_height
        
        canvas_width = max(canvas_width, total_width)
        canvas_height = max(canvas_height, total_height)
        
        scale = min(canvas_width / total_width, canvas_height / total_height, 1.0)
        actual_tile_size = max(int(TILE_SIZE * scale), 20)
        
        actual_width = self.current_level.cols * actual_tile_size
        actual_height = self.current_level.rows * actual_tile_size
        
        offset_x = (canvas_width - actual_width) // 2
        offset_y = (canvas_height - actual_height) // 2
        
        border_padding = 8
        
        bg_x1 = offset_x - border_padding
        bg_y1 = offset_y - border_padding
        bg_x2 = offset_x + actual_width + border_padding
        bg_y2 = offset_y + actual_height + border_padding
        
        self.canvas.create_rectangle(
            bg_x1, bg_y1, bg_x2, bg_y2,
            fill=theme.BG_MEDIUM, outline=theme.BORDER_MEDIUM, width=2
        )
        
        for row in range(self.current_level.rows):
            for col in range(self.current_level.cols):
                tile = self.map_data[row][col]
                x1 = offset_x + col * actual_tile_size
                y1 = offset_y + row * actual_tile_size
                x2 = x1 + actual_tile_size
                y2 = y1 + actual_tile_size
                
                color = MAP_COLORS.get(tile, MAP_COLORS[GROUND])
                
                if tile == WALL:
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2,
                        fill=color, outline=theme.BORDER_DARK, width=1
                    )
                    margin = actual_tile_size // 8
                    self.canvas.create_rectangle(
                        x1 + margin, y1 + margin,
                        x2 - margin, y2 - margin,
                        fill=theme.BG_DARK, outline=''
                    )
                else:
                    self.canvas.create_rectangle(
                        x1, y1, x2, y2,
                        fill=color, outline=theme.BORDER_LIGHT, width=1
                    )
                
                cx = (x1 + x2) // 2
                cy = (y1 + y2) // 2
                icon_size = max(actual_tile_size // 3, 12)
                
                if tile == KEY:
                    self._draw_key_icon(cx, cy, icon_size)
                
                elif tile == CHEST:
                    self._draw_chest_icon(cx, cy, actual_tile_size, False)
                
                elif tile == OPENED_CHEST:
                    self._draw_chest_icon(cx, cy, actual_tile_size, True)
                
                elif tile == TRAP:
                    self._draw_trap_icon(cx, cy, actual_tile_size)
                
                elif tile == EXIT:
                    self._draw_exit_icon(cx, cy, actual_tile_size)
        
        px1 = offset_x + self.player_col * actual_tile_size
        py1 = offset_y + self.player_row * actual_tile_size
        px2 = px1 + actual_tile_size
        py2 = py1 + actual_tile_size
        
        self._draw_player((px1 + px2) // 2, (py1 + py2) // 2, actual_tile_size)
    
    def _draw_key_icon(self, cx, cy, size):
        r = size // 2 + 2
        self.canvas.create_oval(
            cx - r, cy - r, cx + r, cy + r,
            fill=theme.KEY_YELLOW, outline='#B8860B', width=2
        )
        
        inner_r = r // 2
        self.canvas.create_oval(
            cx - inner_r, cy - inner_r, cx + inner_r, cy + inner_r,
            fill=theme.BG_MEDIUM, outline=''
        )
    
    def _draw_chest_icon(self, cx, cy, tile_size, is_open):
        w = tile_size * 0.6
        h = tile_size * 0.4
        
        x1 = cx - w // 2
        y1 = cy - h // 2
        x2 = cx + w // 2
        y2 = cy + h // 2
        
        if is_open:
            self.canvas.create_rectangle(
                x1, y1 + h // 3, x2, y2,
                fill=theme.CHEST_BROWN, outline='#6B4423', width=2
            )
            self.canvas.create_polygon(
                x1, y1 + h // 3,
                cx, y1 - h // 4,
                x2, y1 + h // 3,
                fill=theme.WARNING, outline='#6B4423', width=2
            )
        else:
            self.canvas.create_rectangle(
                x1, y1, x2, y2,
                fill=theme.CHEST_BROWN, outline='#6B4423', width=2
            )
            self.canvas.create_rectangle(
                cx - 4, cy - 4, cx + 4, cy + 4,
                fill=theme.KEY_YELLOW, outline='#B8860B', width=1
            )
    
    def _draw_trap_icon(self, cx, cy, tile_size):
        r = tile_size * 0.3
        
        self.canvas.create_polygon(
            cx, cy - r,
            cx + r * 0.9, cy + r * 0.5,
            cx - r * 0.9, cy + r * 0.5,
            fill=theme.TRAP_RED, outline='#991B1B', width=2
        )
        
        self.canvas.create_text(
            cx, cy + r * 0.1,
            text='!', font=('Arial', int(r), 'bold'),
            fill='white'
        )
    
    def _draw_exit_icon(self, cx, cy, tile_size):
        w = tile_size * 0.5
        h = tile_size * 0.6
        
        x1 = cx - w // 2
        y1 = cy - h // 2
        x2 = cx + w // 2
        y2 = cy + h // 2
        
        self.canvas.create_rectangle(
            x1, y1, x2, y2,
            fill=theme.EXIT_GREEN, outline='#15803D', width=2
        )
        
        self.canvas.create_oval(
            cx + w // 3, cy, cx + w // 3 + 4, cy + 4,
            fill='#15803D', outline=''
        )
    
    def _draw_player(self, cx, cy, tile_size):
        r = tile_size * 0.35
        
        self.canvas.create_oval(
            cx - r, cy - r, cx + r, cy + r,
            fill=theme.PLAYER_BLUE, outline='#1E40AF', width=3
        )
        
        inner_r = r * 0.6
        self.canvas.create_oval(
            cx - inner_r, cy - inner_r, cx + inner_r, cy + inner_r,
            fill='#60A5FA', outline=''
        )
    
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
        
        if not self.game_over:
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
    
    def _show_pause_overlay(self):
        self.pause_overlay.lift()
    
    def _hide_pause_overlay(self):
        self.pause_overlay.lower()
    
    def toggle_pause(self):
        if self.game_over:
            return
        
        self.is_paused = not self.is_paused
        
        if self.is_paused:
            self._show_pause_overlay()
        else:
            self._hide_pause_overlay()
        
        self._update_status_labels()
    
    def restart_level(self):
        if self.is_paused:
            self.is_paused = False
            self._hide_pause_overlay()
        self.start_level(self.current_level_id)
    
    def return_to_main(self):
        self._unbind_keys()
        self.main_frame.destroy()
        self.on_return_main()
    
    def show(self):
        self.main_frame.pack(fill=tk.BOTH, expand=True)
