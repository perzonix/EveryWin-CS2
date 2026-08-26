import json
import os

CONFIGS_DIR = "configs"

DEFAULT_CONFIG = {
    "Language": "RU",
    "EnableAimbot": False,
    "EnableAimbotTeamCheck": True,
    "EnableAimbotVisibilityCheck": True,
    "AimbotFOV": 60,
    "AimbotSmoothing": 3,
    "EnableAimbotPrediction": False,
    "AimbotKey": 6,
    "EnableESPTeamCheck": True,
    "EnableESPSkeletonRendering": True,
    "EnableESPBoxRendering": True,
    "EnableESPTracerRendering": False,
    "EnableESPHealthBarRendering": True,
    "EnableESPNameText": True,
    "EnableESPHealthText": True,
    "EnableESPDistanceText": True,
    "EnableFOVCircle": True,
    "EnableESPBombTimer": True,
    "EnableTriggerbot": False,
    "EnableTriggerbotTeamCheck": True,
    "EnableTriggerbotKeyCheck": True,
    "TriggerbotKey": 5,
    "EnableRecoilControl": False,
    "RecoilControlSmoothing": 1.5,
    "CT_color": "#0080FF",
    "T_color": "#FF8000",
    "FOV_color": "#FFFFFF",
    "EnableAntiFlashbang": False,
    "EnableBhop": False,
    "EnableFovChanger": False,
    "FovChangeSize": 90
}

def ensure_configs_dir():
    if not os.path.exists(CONFIGS_DIR):
        os.makedirs(CONFIGS_DIR)

def get_available_configs():
    ensure_configs_dir()
    files = [f for f in os.listdir(CONFIGS_DIR) if f.endswith(".json")]
    return [os.path.splitext(f)[0] for f in files] if files else ["default"]

def load_config_file(name="default"):
    ensure_configs_dir()
    path = os.path.join(CONFIGS_DIR, f"{name}.json")
    if not os.path.exists(path):
        save_config_file(name, DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()
    
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            merged = DEFAULT_CONFIG.copy()
            merged.update(data)
            return merged
    except Exception:
        return DEFAULT_CONFIG.copy()

def save_config_file(name, data):
    ensure_configs_dir()
    path = os.path.join(CONFIGS_DIR, f"{name}.json")
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except Exception:
        return False

def delete_config_file(name):
    ensure_configs_dir()
    path = os.path.join(CONFIGS_DIR, f"{name}.json")
    if os.path.exists(path) and name != "default":
        os.remove(path)
        return True
    return False