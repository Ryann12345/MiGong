import tkinter as tk
from tkinter import messagebox
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, GAME_TITLE, GAME_INSTRUCTIONS
from levels import LEVELS, TOTAL_LEVELS, get_level
from data_manager import data_manager
from game import Game


class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title(GAME_TITLE)
        self.root.geometry(f'{WINDOW_WIDTH}x{WINDOW_HEIGHT}')
        self.root.resizable(False, False)
        self.root.configure(bg='#2C3E50')
        
        self.game_instance = None
        self._setup_ui()
    
    def _setup_ui(self):
        self.main_frame = tk.Frame(self.root, bg='#2C3E50')
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        title_frame = tk.Frame(self.main_frame, bg='#2C3E50')
        title_frame.pack(pady=60)
        
        title_label = tk.Label(
            title_frame, text='🏰 迷宫寻宝 🏰',
            font=('Microsoft YaHei UI', 36, 'bold'),
            bg='#2C3E50', fg='#F39C12'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame, text='探索迷宫，寻找宝藏！',
            font=('Microsoft YaHei UI', 14),
            bg='#2C3E50', fg='#BDC3C7'
        )
        subtitle_label.pack(pady=10)
        
        buttons_frame = tk.Frame(self.main_frame, bg='#2C3E50')
        buttons_frame.pack(pady=30)
        
        btn_style = {
            'font': ('Microsoft YaHei UI', 16),
            'relief': tk.FLAT,
            'cursor': 'hand2',
            'width': 18,
            'pady': 12
        }
        
        self.start_btn = tk.Button(
            buttons_frame, text='🎮 开始游戏',
            bg='#27AE60', fg='white',
            command=self._show_level_select, **btn_style
        )
        self.start_btn.pack(pady=10)
        
        self.help_btn = tk.Button(
            buttons_frame, text='📖 游戏说明',
            bg='#3498DB', fg='white',
            command=self._show_help, **btn_style
        )
        self.help_btn.pack(pady=10)
        
        self.reset_btn = tk.Button(
            buttons_frame, text='🔄 重置数据',
            bg='#E67E22', fg='white',
            command=self._reset_data, **btn_style
        )
        self.reset_btn.pack(pady=10)
        
        self.exit_btn = tk.Button(
            buttons_frame, text='🚪 退出游戏',
            bg='#C0392B', fg='white',
            command=self._exit_game, **btn_style
        )
        self.exit_btn.pack(pady=10)
        
        status_frame = tk.Frame(self.main_frame, bg='#2C3E50')
        status_frame.pack(side=tk.BOTTOM, pady=20)
        
        unlocked_level = data_manager.get_unlocked_level()
        status_text = f'当前解锁: 第 {unlocked_level} 关 / 共 {TOTAL_LEVELS} 关'
        self.status_label = tk.Label(
            status_frame, text=status_text,
            font=('Microsoft YaHei UI', 11),
            bg='#2C3E50', fg='#95A5A6'
        )
        self.status_label.pack()
    
    def _update_status(self):
        unlocked_level = data_manager.get_unlocked_level()
        status_text = f'当前解锁: 第 {unlocked_level} 关 / 共 {TOTAL_LEVELS} 关'
        self.status_label.config(text=status_text)
    
    def _show_level_select(self):
        self.main_frame.pack_forget()
        
        self.level_select_frame = tk.Frame(self.root, bg='#2C3E50')
        self.level_select_frame.pack(fill=tk.BOTH, expand=True)
        
        back_btn = tk.Button(
            self.level_select_frame, text='← 返回主菜单',
            font=('Microsoft YaHei UI', 12),
            bg='#95A5A6', fg='white', relief=tk.FLAT,
            cursor='hand2', padx=20, pady=8,
            command=self._back_to_main
        )
        back_btn.pack(anchor=tk.NW, padx=20, pady=20)
        
        title_label = tk.Label(
            self.level_select_frame, text='选择关卡',
            font=('Microsoft YaHei UI', 28, 'bold'),
            bg='#2C3E50', fg='#F39C12'
        )
        title_label.pack(pady=10)
        
        unlocked_level = data_manager.get_unlocked_level()
        
        levels_container = tk.Frame(self.level_select_frame, bg='#2C3E50')
        levels_container.pack(pady=30)
        
        for i, level in enumerate(LEVELS):
            level_num = level.level_id
            is_unlocked = level_num <= unlocked_level
            
            best_steps = data_manager.get_best_steps(level_num)
            best_text = f'最少步数: {best_steps}' if best_steps else '最少步数: --'
            
            level_frame = tk.Frame(levels_container, bg='#34495E', padx=30, pady=20)
            level_frame.pack(pady=10, fill=tk.X, padx=50)
            
            info_frame = tk.Frame(level_frame, bg='#34495E')
            info_frame.pack(side=tk.LEFT, fill=tk.X, expand=True)
            
            level_title = tk.Label(
                info_frame, text=level.name,
                font=('Microsoft YaHei UI', 16, 'bold'),
                bg='#34495E', fg='#ECF0F1'
            )
            level_title.pack(anchor=tk.W)
            
            best_label = tk.Label(
                info_frame, text=best_text,
                font=('Microsoft YaHei UI', 11),
                bg='#34495E', fg='#95A5A6'
            )
            best_label.pack(anchor=tk.W)
            
            if is_unlocked:
                btn = tk.Button(
                    level_frame, text='开始挑战',
                    font=('Microsoft YaHei UI', 12),
                    bg='#27AE60', fg='white', relief=tk.FLAT,
                    cursor='hand2', padx=20, pady=8,
                    command=lambda lvl=level_num: self._start_game(lvl)
                )
                btn.pack(side=tk.RIGHT)
            else:
                lock_label = tk.Label(
                    level_frame, text='🔒 未解锁',
                    font=('Microsoft YaHei UI', 12),
                    bg='#34495E', fg='#7F8C8D'
                )
                lock_label.pack(side=tk.RIGHT)
    
    def _back_to_main(self):
        if hasattr(self, 'level_select_frame'):
            self.level_select_frame.destroy()
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        self._update_status()
    
    def _start_game(self, level_id):
        if hasattr(self, 'level_select_frame'):
            self.level_select_frame.destroy()
        
        self.game_instance = Game(self.root, self._on_game_return)
        self.game_instance.start_level(level_id)
    
    def _on_game_return(self):
        self.game_instance = None
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        self._update_status()
    
    def _show_help(self):
        help_window = tk.Toplevel(self.root)
        help_window.title('📖 游戏说明')
        help_window.geometry('500x550')
        help_window.resizable(False, False)
        help_window.configure(bg='#2C3E50')
        help_window.transient(self.root)
        help_window.grab_set()
        
        title_label = tk.Label(
            help_window, text='📖 游戏说明',
            font=('Microsoft YaHei UI', 20, 'bold'),
            bg='#2C3E50', fg='#F39C12'
        )
        title_label.pack(pady=20)
        
        text_frame = tk.Frame(help_window, bg='#34495E')
        text_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)
        
        text_widget = tk.Text(
            text_frame, font=('Microsoft YaHei UI', 11),
            bg='#34495E', fg='#ECF0F1',
            wrap=tk.WORD, padx=20, pady=20,
            relief=tk.FLAT
        )
        text_widget.insert(tk.END, GAME_INSTRUCTIONS)
        text_widget.config(state=tk.DISABLED)
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        close_btn = tk.Button(
            help_window, text='知道了',
            font=('Microsoft YaHei UI', 12),
            bg='#3498DB', fg='white', relief=tk.FLAT,
            cursor='hand2', padx=30, pady=10,
            command=help_window.destroy
        )
        close_btn.pack(pady=20)
    
    def _reset_data(self):
        result = messagebox.askyesno(
            '确认重置',
            '确定要重置所有游戏数据吗？\n\n'
            '这将清除：\n'
            '- 已解锁的关卡进度\n'
            '- 历史最少步数记录\n\n'
            '此操作不可撤销！'
        )
        
        if result:
            data_manager.reset_data()
            self._update_status()
            messagebox.showinfo('重置成功', '游戏数据已重置！')
    
    def _exit_game(self):
        result = messagebox.askyesno('确认退出', '确定要退出游戏吗？')
        if result:
            self.root.quit()


def main():
    root = tk.Tk()
    
    try:
        root.iconbitmap()
    except tk.TclError:
        pass
    
    app = MainApp(root)
    root.mainloop()


if __name__ == '__main__':
    main()
