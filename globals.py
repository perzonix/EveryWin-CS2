import win32api
from ext import offsets
from ext.datatypes import *
import os

CHEAT_NAME = "EveryWin"

SCREEN_WIDTH = win32api.GetSystemMetrics(0)
SCREEN_HEIGHT = win32api.GetSystemMetrics(1)

GAME_OFFSETS = offsets.get_offsets()

SAVE_FILE = os.path.join(os.getcwd(), "settings.json")

CHEAT_SETTINGS = {
    "Language": "RU",

    "EnableAntiFlashbang": False,
    "EnableFovChanger": False,
    "FovChangeSize": 90,
    
    "EnableAimbot": False,
    "EnableAimbotPrediction": False,
    "EnableAimbotTeamCheck": False,
    "EnableAimbotVisibilityCheck": False,
    "AimbotFOV": 75,
    "AimbotSmoothing": 1,
    "AimPosition": "Head",
    "AimbotKey": 6,
    
    "EnableRecoilControl": False,
    "RecoilControlSmoothing": 1.0,

    "EnableTriggerbot": False,
    "EnableTriggerbotKeyCheck": False,
    "TriggerbotKey": 17,
    "EnableTriggerbotTeamCheck": False,

    "EnableESPDistanceRendering": False,
    "EnableESPTeamCheck": False,
    "EnableESPSkeletonRendering": False,
    "EnableESPBoxRendering": False,
    "EnableESPTracerRendering": False,
    "EnableESPNameText": False,
    "EnableESPHealthBarRendering": False,
    "EnableESPHealthText": False,
    "EnableESPDistanceText": False,
    "EnableFOVCircle": True,
    "EnableESPBombTimer": False,
    
    "CT_color": "#0088FF",
    "T_color": "#FF3333",
    "FOV_color": "#FFFFFF",

    "EnableBhop": False,
}

RCS_CTRL_BY_AIMBOT = False