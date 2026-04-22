TILE_SIZE = 50
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 700

WALL = 0
GROUND = 1
KEY = 2
CHEST = 3
TRAP = 4
EXIT = 5
PLAYER = 6
OPENED_CHEST = 7

MAP_COLORS = {
    WALL: '#3D3D5C',
    GROUND: '#2A2A3E',
    KEY: '#FFD700',
    CHEST: '#CD853F',
    TRAP: '#DC143C',
    EXIT: '#32CD32',
    PLAYER: '#4169E1',
    OPENED_CHEST: '#8B7355'
}

COLORS = MAP_COLORS

INITIAL_HEALTH = 3
TRAP_DAMAGE = 1

DATA_FILE = 'game_save.json'
TOTAL_LEVELS = 3

GAME_TITLE = '迷宫寻宝'
GAME_INSTRUCTIONS = '''【游戏说明】

🎮 游戏目标：
在迷宫中找到钥匙、打开宝箱，最后到达出口即可通关！

⌨️ 操作方式：
- 方向键 ↑ ↓ ← → 或 W A S D 控制角色移动
- P 键：暂停/继续游戏
- R 键：重新开始当前关卡
- ESC 键：返回主菜单

📜 游戏规则：
1. 玩家初始拥有 3 格血量
2. 必须按顺序：拿钥匙 → 开宝箱 → 到出口
3. 踩到陷阱会扣除 1 格血量
4. 血量归零则游戏失败
5. 步数越少，成绩越好！

💡 小提示：
- 仔细规划路线，避开陷阱
- 记住钥匙和宝箱的位置
- 好的策略能帮你用最少步数通关！'''


class Theme:
    BG_DARK = '#1A1A2E'
    BG_MEDIUM = '#16213E'
    BG_LIGHT = '#0F3460'
    BG_CARD = '#1E1E3A'
    
    TEXT_PRIMARY = '#E8E8F0'
    TEXT_SECONDARY = '#A0A0B8'
    TEXT_MUTED = '#6A6A8A'
    TEXT_ACCENT = '#E94560'
    
    SUCCESS = '#10B981'
    WARNING = '#F59E0B'
    DANGER = '#EF4444'
    INFO = '#3B82F6'
    
    KEY_YELLOW = '#F59E0B'
    CHEST_BROWN = '#B45309'
    EXIT_GREEN = '#22C55E'
    TRAP_RED = '#DC2626'
    PLAYER_BLUE = '#2563EB'
    
    BORDER_LIGHT = '#2A2A4A'
    BORDER_MEDIUM = '#3A3A5A'
    BORDER_DARK = '#4A4A6A'
    
    BUTTON_PRIMARY = '#E94560'
    BUTTON_PRIMARY_HOVER = '#FF5A7A'
    BUTTON_PRIMARY_ACTIVE = '#C93550'
    
    BUTTON_SECONDARY = '#3B82F6'
    BUTTON_SECONDARY_HOVER = '#60A5FA'
    BUTTON_SECONDARY_ACTIVE = '#2563EB'
    
    BUTTON_SUCCESS = '#10B981'
    BUTTON_SUCCESS_HOVER = '#34D399'
    BUTTON_SUCCESS_ACTIVE = '#059669'
    
    BUTTON_WARNING = '#F59E0B'
    BUTTON_WARNING_HOVER = '#FBBF24'
    BUTTON_WARNING_ACTIVE = '#D97706'
    
    BUTTON_NEUTRAL = '#4B5563'
    BUTTON_NEUTRAL_HOVER = '#6B7280'
    BUTTON_NEUTRAL_ACTIVE = '#374151'
    
    BUTTON_TEXT = '#FFFFFF'
    
    FONT_FAMILY = 'Microsoft YaHei UI'
    
    FONT_H1 = (FONT_FAMILY, 28, 'bold')
    FONT_H2 = (FONT_FAMILY, 20, 'bold')
    FONT_H3 = (FONT_FAMILY, 16, 'bold')
    
    FONT_TITLE = (FONT_FAMILY, 18, 'bold')
    FONT_SUBTITLE = (FONT_FAMILY, 14)
    FONT_BODY = (FONT_FAMILY, 12)
    FONT_SMALL = (FONT_FAMILY, 11)
    
    FONT_BUTTON = (FONT_FAMILY, 12, 'bold')
    FONT_BUTTON_SMALL = (FONT_FAMILY, 11)
    
    PADDING_XS = 4
    PADDING_SM = 8
    PADDING_MD = 12
    PADDING_LG = 16
    PADDING_XL = 24
    PADDING_2XL = 32
    
    MARGIN_XS = 4
    MARGIN_SM = 8
    MARGIN_MD = 12
    MARGIN_LG = 16
    MARGIN_XL = 24
    
    CORNER_SM = 4
    CORNER_MD = 8
    CORNER_LG = 12
    CORNER_XL = 16
    
    BUTTON_HEIGHT = 36
    BUTTON_HEIGHT_SM = 32
    
    HUD_HEIGHT = 72
    BOTTOM_BAR_HEIGHT = 56


theme = Theme()
