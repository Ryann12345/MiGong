import tkinter as tk
from tkinter import messagebox
from constants import WINDOW_WIDTH, WINDOW_HEIGHT, GAME_TITLE, GAME_INSTRUCTIONS, theme
from levels import LEVELS, TOTAL_LEVELS, get_level
from data_manager import data_manager
from game import Game, StyleButton


class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title(GAME_TITLE)
        self.root.geometry(f'{WINDOW_WIDTH}x{WINDOW_HEIGHT}')
        self.root.resizable(False, False)
        self.root.configure(bg=theme.BG_DARK)
        
        self.game_instance = None
        self._setup_ui()
    
    def _setup_ui(self):
        self.main_frame = tk.Frame(self.root, bg=theme.BG_DARK)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        top_spacer = tk.Frame(self.main_frame, bg=theme.BG_DARK, height=60)
        top_spacer.pack()
        
        title_container = tk.Frame(self.main_frame, bg=theme.BG_DARK)
        title_container.pack()
        
        title_card = tk.Frame(title_container, bg=theme.BG_CARD)
        title_card.pack(padx=theme.PADDING_2XL, pady=theme.PADDING_LG)
        
        title_card.config(
            highlightbackground=theme.BORDER_MEDIUM,
            highlightthickness=2
        )
        
        title_inner = tk.Frame(title_card, bg=theme.BG_CARD)
        title_inner.pack(padx=theme.PADDING_2XL, pady=theme.PADDING_2XL)
        
        icon_label = tk.Label(
            title_inner, text='🏰', font=('Arial', 48),
            bg=theme.BG_CARD
        )
        icon_label.pack(pady=(0, theme.PADDING_SM))
        
        title_label = tk.Label(
            title_inner, text='迷宫寻宝',
            font=theme.FONT_H1,
            bg=theme.BG_CARD, fg=theme.TEXT_PRIMARY
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_inner, text='探索迷宫，寻找宝藏！',
            font=theme.FONT_SUBTITLE,
            bg=theme.BG_CARD, fg=theme.TEXT_SECONDARY
        )
        subtitle_label.pack(pady=theme.PADDING_SM)
        
        buttons_frame = tk.Frame(self.main_frame, bg=theme.BG_DARK)
        buttons_frame.pack(pady=theme.PADDING_XL)
        
        button_container = tk.Frame(buttons_frame, bg=theme.BG_DARK)
        button_container.pack()
        
        btn_width = 20
        
        self.start_btn = StyleButton(
            button_container, text='🎮 开始游戏',
            style='primary', command=self._show_level_select
        )
        self.start_btn.pack(pady=theme.PADDING_SM, fill=tk.X)
        
        self.help_btn = StyleButton(
            button_container, text='📖 游戏说明',
            style='secondary', command=self._show_help
        )
        self.help_btn.pack(pady=theme.PADDING_SM, fill=tk.X)
        
        self.reset_btn = StyleButton(
            button_container, text='🔄 重置数据',
            style='warning', command=self._reset_data
        )
        self.reset_btn.pack(pady=theme.PADDING_SM, fill=tk.X)
        
        self.exit_btn = StyleButton(
            button_container, text='🚪 退出游戏',
            style='neutral', command=self._exit_game
        )
        self.exit_btn.pack(pady=theme.PADDING_SM, fill=tk.X)
        
        bottom_frame = tk.Frame(self.main_frame, bg=theme.BG_DARK)
        bottom_frame.pack(side=tk.BOTTOM, pady=theme.PADDING_XL)
        
        unlocked_level = data_manager.get_unlocked_level()
        status_text = f'当前解锁: 第 {unlocked_level} 关 / 共 {TOTAL_LEVELS} 关'
        self.status_label = tk.Label(
            bottom_frame, text=status_text,
            font=theme.FONT_SMALL,
            bg=theme.BG_DARK, fg=theme.TEXT_MUTED
        )
        self.status_label.pack()
    
    def _update_status(self):
        unlocked_level = data_manager.get_unlocked_level()
        status_text = f'当前解锁: 第 {unlocked_level} 关 / 共 {TOTAL_LEVELS} 关'
        self.status_label.config(text=status_text)
    
    def _show_level_select(self):
        self.main_frame.pack_forget()
        
        self.level_select_frame = tk.Frame(self.root, bg=theme.BG_DARK)
        self.level_select_frame.pack(fill=tk.BOTH, expand=True)
        
        top_spacer = tk.Frame(self.level_select_frame, bg=theme.BG_DARK, height=16)
        top_spacer.pack(side=tk.TOP)
        
        top_bar = tk.Frame(self.level_select_frame, bg=theme.BG_MEDIUM, height=64)
        top_bar.pack(fill=tk.X, side=tk.TOP)
        top_bar.pack_propagate(False)
        
        separator = tk.Frame(self.level_select_frame, bg=theme.BORDER_LIGHT, height=1)
        separator.pack(fill=tk.X, side=tk.TOP)
        
        back_container = tk.Frame(top_bar, bg=theme.BG_MEDIUM)
        back_container.pack(side=tk.LEFT, padx=theme.PADDING_2XL, fill=tk.Y)
        
        self.back_btn = StyleButton(
            back_container, text='← 返回主菜单',
            style='neutral', command=self._back_to_main
        )
        self.back_btn.pack(fill=tk.Y)
        
        title_container = tk.Frame(self.level_select_frame, bg=theme.BG_DARK)
        title_container.pack(pady=(theme.PADDING_2XL, theme.PADDING_LG))
        
        level_title = tk.Label(
            title_container, text='选择关卡',
            font=theme.FONT_H2,
            bg=theme.BG_DARK, fg=theme.TEXT_PRIMARY
        )
        level_title.pack()
        
        level_subtitle = tk.Label(
            title_container, text='选择已解锁的关卡开始游戏',
            font=theme.FONT_SMALL,
            bg=theme.BG_DARK, fg=theme.TEXT_MUTED
        )
        level_subtitle.pack(pady=theme.PADDING_SM)
        
        canvas_frame = tk.Frame(self.level_select_frame, bg=theme.BG_DARK)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=theme.PADDING_2XL)
        
        canvas_inner = tk.Frame(canvas_frame, bg=theme.BG_DARK)
        canvas_inner.pack()
        
        unlocked_level = data_manager.get_unlocked_level()
        
        for level in LEVELS:
            level_num = level.level_id
            is_unlocked = level_num <= unlocked_level
            
            level_card = tk.Frame(canvas_inner, bg=theme.BG_CARD)
            level_card.pack(pady=theme.PADDING_LG, fill=tk.X)
            
            level_card.config(
                highlightbackground=theme.BORDER_MEDIUM if is_unlocked else theme.BORDER_LIGHT,
                highlightthickness=2
            )
            
            card_inner = tk.Frame(level_card, bg=theme.BG_CARD)
            card_inner.pack(padx=theme.PADDING_2XL, pady=theme.PADDING_LG, fill=tk.X)
            
            left_part = tk.Frame(card_inner, bg=theme.BG_CARD)
            left_part.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            
            level_icon_text = '🏰' if is_unlocked else '🔒'
            icon_label = tk.Label(
                left_part, text=level_icon_text, font=('Arial', 32),
                bg=theme.BG_CARD
            )
            icon_label.pack(side=tk.LEFT, padx=(0, theme.PADDING_LG))
            
            info_part = tk.Frame(left_part, bg=theme.BG_CARD)
            info_part.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            
            level_name_label = tk.Label(
                info_part, text=level.name,
                font=theme.FONT_H3,
                bg=theme.BG_CARD, fg=theme.TEXT_PRIMARY if is_unlocked else theme.TEXT_MUTED
            )
            level_name_label.pack(anchor=tk.W)
            
            best_steps = data_manager.get_best_steps(level_num)
            if best_steps:
                best_text = f'最少步数: {best_steps} 步'
            else:
                best_text = '最少步数: --' if is_unlocked else '关卡未解锁'
            
            best_label = tk.Label(
                info_part, text=best_text,
                font=theme.FONT_SMALL,
                bg=theme.BG_CARD, fg=theme.TEXT_SECONDARY if is_unlocked else theme.TEXT_MUTED
            )
            best_label.pack(anchor=tk.W, pady=(theme.PADDING_SM, 0))
            
            right_part = tk.Frame(card_inner, bg=theme.BG_CARD)
            right_part.pack(side=tk.RIGHT)
            
            if is_unlocked:
                play_btn = StyleButton(
                    right_part, text='开始挑战',
                    style='success', command=lambda lvl=level_num: self._start_game(lvl)
                )
                play_btn.pack()
            else:
                lock_status = tk.Label(
                    right_part, text='🔒 未解锁',
                    font=theme.FONT_BODY,
                    bg=theme.BG_CARD, fg=theme.TEXT_MUTED
                )
                lock_status.pack()
    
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
        help_window.geometry('520x600')
        help_window.resizable(False, False)
        help_window.configure(bg=theme.BG_DARK)
        help_window.transient(self.root)
        help_window.grab_set()
        
        help_window.update_idletasks()
        x = self.root.winfo_x() + (self.root.winfo_width() - help_window.winfo_width()) // 2
        y = self.root.winfo_y() + (self.root.winfo_height() - help_window.winfo_height()) // 2
        help_window.geometry(f'+{x}+{y}')
        
        title_label = tk.Label(
            help_window, text='📖 游戏说明',
            font=theme.FONT_H2,
            bg=theme.BG_DARK, fg=theme.TEXT_PRIMARY
        )
        title_label.pack(pady=theme.PADDING_LG)
        
        content_frame = tk.Frame(help_window, bg=theme.BG_CARD)
        content_frame.pack(padx=theme.PADDING_LG, pady=0, fill=tk.BOTH, expand=True)
        
        content_frame.config(
            highlightbackground=theme.BORDER_MEDIUM,
            highlightthickness=2
        )
        
        text_widget = tk.Text(
            content_frame, font=theme.FONT_BODY,
            bg=theme.BG_CARD, fg=theme.TEXT_PRIMARY,
            wrap=tk.WORD, padx=theme.PADDING_LG, pady=theme.PADDING_LG,
            relief=tk.FLAT, cursor='arrow'
        )
        text_widget.insert(tk.END, GAME_INSTRUCTIONS)
        text_widget.config(state=tk.DISABLED)
        text_widget.pack(fill=tk.BOTH, expand=True)
        
        btn_frame = tk.Frame(help_window, bg=theme.BG_DARK)
        btn_frame.pack(pady=theme.PADDING_LG)
        
        close_btn = StyleButton(
            btn_frame, text='知道了',
            style='secondary', command=help_window.destroy
        )
        close_btn.pack()
    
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
