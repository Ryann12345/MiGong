TILE_SIZE = 50
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 650

WALL = 0
GROUND = 1
KEY = 2
CHEST = 3
TRAP = 4
EXIT = 5
PLAYER = 6
OPENED_CHEST = 7

COLORS = {
    WALL: '#4A4A4A',
    GROUND: '#F5F5DC',
    KEY: '#FFD700',
    CHEST: '#8B4513',
    TRAP: '#FF4444',
    EXIT: '#00FF7F',
    PLAYER: '#4169E1',
    OPENED_CHEST: '#A0522D'
}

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
