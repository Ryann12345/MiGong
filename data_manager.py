import json
import os
from constants import DATA_FILE, TOTAL_LEVELS


class DataManager:
    def __init__(self):
        self.data_file = DATA_FILE
        self.data = self._load_data()
    
    def _load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    return self._validate_data(data)
            except (json.JSONDecodeError, IOError):
                pass
        return self._get_default_data()
    
    def _get_default_data(self):
        return {
            'unlocked_level': 1,
            'best_steps': {}
        }
    
    def _validate_data(self, data):
        validated = self._get_default_data()
        if isinstance(data, dict):
            if 'unlocked_level' in data and isinstance(data['unlocked_level'], int):
                validated['unlocked_level'] = max(1, min(data['unlocked_level'], TOTAL_LEVELS))
            if 'best_steps' in data and isinstance(data['best_steps'], dict):
                for key, value in data['best_steps'].items():
                    try:
                        level_id = int(key)
                        if 1 <= level_id <= TOTAL_LEVELS and isinstance(value, int):
                            validated['best_steps'][level_id] = value
                    except (ValueError, TypeError):
                        continue
        return validated
    
    def _save_data(self):
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
        except IOError:
            pass
    
    def get_unlocked_level(self):
        return self.data.get('unlocked_level', 1)
    
    def set_unlocked_level(self, level):
        current = self.data.get('unlocked_level', 1)
        if level > current and level <= TOTAL_LEVELS:
            self.data['unlocked_level'] = level
            self._save_data()
    
    def get_best_steps(self, level_id):
        return self.data['best_steps'].get(level_id, None)
    
    def update_best_steps(self, level_id, steps):
        current = self.get_best_steps(level_id)
        if current is None or steps < current:
            self.data['best_steps'][level_id] = steps
            self._save_data()
            return True
        return False
    
    def reset_data(self):
        self.data = self._get_default_data()
        self._save_data()


data_manager = DataManager()
