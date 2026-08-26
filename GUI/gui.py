import ctypes
from ctypes import wintypes
import os
import threading
import time
import win32api
import win32gui
import customtkinter as ctk
from PIL import Image
import config_manager
import globals
from tkinter import colorchooser

user32 = ctypes.WinDLL("user32", use_last_error=True)
SetWindowDisplayAffinity = user32.SetWindowDisplayAffinity
SetWindowDisplayAffinity.argtypes = [wintypes.HWND, wintypes.DWORD]
SetWindowDisplayAffinity.restype = wintypes.BOOL

WDA_EXCLUDEFROMCAPTURE = 0x00000011
WDA_NONE = 0x00000000

KeyNames = {
    1: "ЛКМ / LKEY",
    2: "ПКМ / RKEY",
    4: "СКМ / MKEY",
    5: "M5",
    6: "M4",
    16: "SHIFT",
    17: "CTRL",
    18: "ALT",
    32: "SPACE",
    45: "INSERT",
}

LANG = {
    "RU": {
        "aim": "Аимбот",
        "esp": "Визуалы",
        "trigger": "Триггербот",
        "recoil": "Отдача",
        "colors": "Цвета",
        "configs": "Конфиги",
        "misc": "Разное",
        "settings": "Настройки",
        "streamproof": "Защита стрима",
        "lang_select": "Язык интерфейса",
        "enable_aim": "Включить Аимбот",
        "team_check": "Проверка команды",
        "vis_check": "Проверка видимости",
        "aim_fov": "Угол обзора (FOV)",
        "aim_smooth": "Сглаживание",
        "aim_pred": "Упреждение движения",
        "aim_key": "Клавиша Аимбота",
        "esp_skeletons": "Скелеты",
        "esp_boxes": "Боксы",
        "esp_tracers": "Линии (Tracers)",
        "esp_hp_bar": "Полоска HP",
        "esp_names": "Имена игроков",
        "esp_hp_text": "Число HP",
        "esp_dist_text": "Дистанция",
        "esp_fov_circle": "Круг FOV",
        "esp_bomb_timer": "Таймер бомбы",
        "enable_trig": "Включить Триггербот",
        "trig_hold": "Работа по зажатию",
        "trig_key": "Клавиша Триггербота",
        "enable_rcs": "Включить RCS",
        "rcs_smooth": "Сглаживание RCS",
        "ct_color": "Цвет спецназа (CT)",
        "t_color": "Цвет террористов (T)",
        "fov_color": "Цвет круга FOV",
        "anti_flash": "Анти-Флеш",
        "bhop": "Распрыжка (Bhop)",
        "fov_changer": "Смена FOV",
        "cam_fov": "Угол обзора камеры",
        "press_key": "Нажмите клавишу...",
        "pick": "Выбрать",
        "off": "Выключено",
        "cfg_list": "Выбор конфига",
        "cfg_name": "Имя нового конфига",
        "cfg_load": "Загрузить",
        "cfg_save": "Сохранить",
        "cfg_create": "Создать",
        "cfg_delete": "Удалить",
    },
    "EN": {
        "aim": "Aimbot",
        "esp": "Visuals",
        "trigger": "Triggerbot",
        "recoil": "Recoil Control",
        "colors": "Colors",
        "configs": "Configs",
        "misc": "Misc",
        "settings": "Settings",
        "streamproof": "Streamproof",
        "lang_select": "Interface Language",
        "enable_aim": "Enable Aimbot",
        "team_check": "Team Check",
        "vis_check": "Visibility Check",
        "aim_fov": "Aimbot FOV",
        "aim_smooth": "Smoothing",
        "aim_pred": "Target Prediction",
        "aim_key": "Aimbot Key",
        "esp_skeletons": "Skeletons",
        "esp_boxes": "Boxes",
        "esp_tracers": "Tracers",
        "esp_hp_bar": "Health Bar",
        "esp_names": "Player Names",
        "esp_hp_text": "Health Text",
        "esp_dist_text": "Distance Text",
        "esp_fov_circle": "FOV Circle",
        "esp_bomb_timer": "Bomb Timer",
        "enable_trig": "Enable Triggerbot",
        "trig_hold": "On Key Hold Only",
        "trig_key": "Triggerbot Key",
        "enable_rcs": "Enable RCS",
        "rcs_smooth": "RCS Smoothing",
        "ct_color": "Counter-Terrorist Color",
        "t_color": "Terrorist Color",
        "fov_color": "FOV Circle Color",
        "anti_flash": "Anti-Flashbang",
        "bhop": "Bunnyhop",
        "fov_changer": "FOV Changer",
        "cam_fov": "Camera FOV",
        "press_key": "Press any key...",
        "pick": "Choose",
        "off": "Disabled",
        "cfg_list": "Select Config",
        "cfg_name": "New Config Name",
        "cfg_load": "Load",
        "cfg_save": "Save",
        "cfg_create": "Create",
        "cfg_delete": "Delete",
    },
}

ctk.set_appearance_mode("Dark")


def set_dark_titlebar(window):
    try:
        window.update()
        DWMWA_USE_IMMERSIVE_DARK_MODE = 20
        hwnd = user32.GetAncestor(window.winfo_id(), 2)
        if not hwnd:
            hwnd = window.winfo_id()
        rendering = ctypes.c_int(1)
        ctypes.windll.dwmapi.DwmSetWindowAttribute(
            hwnd,
            DWMWA_USE_IMMERSIVE_DARK_MODE,
            ctypes.byref(rendering),
            ctypes.sizeof(rendering),
        )
    except Exception:
        pass


class MainGUI(ctk.CTk):

    def __init__(self, config):
        super().__init__()
        self.config = config
        self.cur_lang = self.config.get("Language", "RU")
        self.current_cfg_name = "default"
        self.is_running = True

        title_name = getattr(globals, "CHEAT_NAME", "EveryWin")
        self.title(title_name)
        self.geometry("960x620")
        self.resizable(True, True)
        self.minsize(900, 550)

        icon_path = os.path.join(
            os.path.dirname(__file__), "..", "icon.ico"
        )
        if not os.path.exists(icon_path):
            icon_path = "icon.ico"

        if os.path.exists(icon_path):
            try:
                self.iconbitmap(icon_path)
            except Exception:
                pass

        self.configure(fg_color="#000000")
        set_dark_titlebar(self)

        self.is_streamproof = False
        self.is_hidden = False

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.protocol("WM_DELETE_WINDOW", self.on_close)

        self._create_sidebar(title_name)
        self._create_tabs()

        self.attributes("-topmost", True)
        self.attributes("-alpha", 1.0)
        self.lift()
        self.focus_force()

        threading.Thread(target=self._listen_hide_key, daemon=True).start()

    def t(self, key):
        return LANG.get(self.cur_lang, LANG["RU"]).get(key, key)

    def on_close(self):
        self.is_running = False
        self.destroy()

    def _create_sidebar(self, title_name):
        sidebar = ctk.CTkFrame(
            self, width=240, corner_radius=0, fg_color="#080808"
        )
        sidebar.grid(row=0, column=0, sticky="nsew")

        logo_card = ctk.CTkFrame(
            sidebar, fg_color="#FFFFFF", corner_radius=14, width=95, height=95
        )
        logo_card.pack(pady=(25, 20))
        logo_card.pack_propagate(False)

        logo_path = os.path.join(
            os.path.dirname(__file__), "..", "logo.png"
        )
        if not os.path.exists(logo_path):
            logo_path = "logo.png"

        if os.path.exists(logo_path):
            try:
                img = Image.open(logo_path)
                logo_img = ctk.CTkImage(
                    light_image=img, dark_image=img, size=(80, 80)
                )
                logo_label = ctk.CTkLabel(logo_card, image=logo_img, text="")
                logo_label.place(relx=0.5, rely=0.5, anchor="center")
            except Exception:
                logo_label = ctk.CTkLabel(
                    logo_card,
                    text="EW",
                    font=ctk.CTkFont(size=36, weight="bold"),
                    text_color="#000000",
                )
                logo_label.place(relx=0.5, rely=0.5, anchor="center")
        else:
            logo_label = ctk.CTkLabel(
                logo_card,
                text="EW",
                font=ctk.CTkFont(size=36, weight="bold"),
                text_color="#000000",
            )
            logo_label.place(relx=0.5, rely=0.5, anchor="center")

        self.tabs_buttons = {}
        self.tabs_info = [
            ("aim", "aim"),
            ("esp", "esp"),
            ("trigger", "trigger"),
            ("recoil", "recoil"),
            ("colors", "colors"),
            ("configs", "configs"),
            ("misc", "misc"),
            ("settings", "settings"),
        ]

        for tab_id, lang_key in self.tabs_info:
            btn = ctk.CTkButton(
                sidebar,
                text=self.t(lang_key),
                font=ctk.CTkFont(size=15, weight="bold"),
                fg_color="#121212",
                hover_color="#252525",
                text_color="#A0A0A0",
                height=42,
                corner_radius=8,
                command=lambda t=tab_id: self.select_tab(t),
            )
            btn.pack(pady=4, padx=16, fill="x")
            self.tabs_buttons[tab_id] = btn

        self.btn_streamproof = ctk.CTkSwitch(
            sidebar,
            text=self.t("streamproof"),
            font=ctk.CTkFont(size=14, weight="bold"),
            progress_color="#FFFFFF",
            button_color="#E0E0E0",
            button_hover_color="#FFFFFF",
            switch_width=46,
            switch_height=24,
            command=self.toggle_streamproof,
        )
        self.btn_streamproof.pack(side="bottom", pady=25, padx=16)

    def _create_tabs(self):
        self.container = ctk.CTkFrame(
            self,
            corner_radius=12,
            fg_color="#0A0A0A",
            border_width=1,
            border_color="#1F1F1F",
        )
        self.container.grid(row=0, column=1, padx=16, pady=16, sticky="nsew")

        self.tab_aim = ctk.CTkScrollableFrame(
            self.container, fg_color="transparent"
        )
        self._add_switch(self.tab_aim, self.t("enable_aim"), "EnableAimbot")
        self._add_switch(
            self.tab_aim, self.t("team_check"), "EnableAimbotTeamCheck"
        )
        self._add_switch(
            self.tab_aim, self.t("vis_check"), "EnableAimbotVisibilityCheck"
        )
        self._add_slider(
            self.tab_aim, self.t("aim_fov"), "AimbotFOV", 10, 300
        )
        self._add_slider(
            self.tab_aim, self.t("aim_smooth"), "AimbotSmoothing", 1, 10
        )
        self._add_switch(
            self.tab_aim, self.t("aim_pred"), "EnableAimbotPrediction"
        )
        self._add_keybinder(self.tab_aim, self.t("aim_key"), "AimbotKey")

        self.tab_esp = ctk.CTkScrollableFrame(
            self.container, fg_color="transparent"
        )
        self._add_switch(
            self.tab_esp, self.t("team_check"), "EnableESPTeamCheck"
        )
        self._add_switch(
            self.tab_esp, self.t("esp_skeletons"), "EnableESPSkeletonRendering"
        )
        self._add_switch(
            self.tab_esp, self.t("esp_boxes"), "EnableESPBoxRendering"
        )
        self._add_switch(
            self.tab_esp, self.t("esp_tracers"), "EnableESPTracerRendering"
        )
        self._add_switch(
            self.tab_esp, self.t("esp_hp_bar"), "EnableESPHealthBarRendering"
        )
        self._add_switch(
            self.tab_esp, self.t("esp_names"), "EnableESPNameText"
        )
        self._add_switch(
            self.tab_esp, self.t("esp_hp_text"), "EnableESPHealthText"
        )
        self._add_switch(
            self.tab_esp, self.t("esp_dist_text"), "EnableESPDistanceText"
        )
        self._add_switch(
            self.tab_esp, self.t("esp_fov_circle"), "EnableFOVCircle"
        )
        self._add_switch(
            self.tab_esp, self.t("esp_bomb_timer"), "EnableESPBombTimer"
        )

        self.tab_trigger = ctk.CTkScrollableFrame(
            self.container, fg_color="transparent"
        )
        self._add_switch(
            self.tab_trigger, self.t("enable_trig"), "EnableTriggerbot"
        )
        self._add_switch(
            self.tab_trigger, self.t("team_check"), "EnableTriggerbotTeamCheck"
        )
        self._add_switch(
            self.tab_trigger, self.t("trig_hold"), "EnableTriggerbotKeyCheck"
        )
        self._add_keybinder(
            self.tab_trigger, self.t("trig_key"), "TriggerbotKey"
        )

        self.tab_recoil = ctk.CTkScrollableFrame(
            self.container, fg_color="transparent"
        )
        self._add_switch(
            self.tab_recoil, self.t("enable_rcs"), "EnableRecoilControl"
        )
        self._add_slider(
            self.tab_recoil,
            self.t("rcs_smooth"),
            "RecoilControlSmoothing",
            1.0,
            3.0,
            is_float=True,
        )

        self.tab_colors = ctk.CTkScrollableFrame(
            self.container, fg_color="transparent"
        )
        self._add_color_picker(self.tab_colors, self.t("ct_color"), "CT_color")
        self._add_color_picker(self.tab_colors, self.t("t_color"), "T_color")
        self._add_color_picker(
            self.tab_colors, self.t("fov_color"), "FOV_color"
        )

        self.tab_configs = ctk.CTkScrollableFrame(
            self.container, fg_color="transparent"
        )
        self._build_configs_tab()

        self.tab_misc = ctk.CTkScrollableFrame(
            self.container, fg_color="transparent"
        )
        self._add_switch(
            self.tab_misc, self.t("anti_flash"), "EnableAntiFlashbang"
        )
        self._add_switch(self.tab_misc, self.t("bhop"), "EnableBhop")
        self._add_switch(
            self.tab_misc, self.t("fov_changer"), "EnableFovChanger"
        )
        self._add_slider(
            self.tab_misc, self.t("cam_fov"), "FovChangeSize", 50, 170
        )

        self.tab_settings = ctk.CTkScrollableFrame(
            self.container, fg_color="transparent"
        )
        lbl_lang = ctk.CTkLabel(
            self.tab_settings,
            text=self.t("lang_select"),
            font=ctk.CTkFont(size=15, weight="bold"),
        )
        lbl_lang.pack(anchor="w", padx=14, pady=(18, 8))

        seg_lang = ctk.CTkSegmentedButton(
            self.tab_settings,
            values=["RU", "EN"],
            selected_color="#FFFFFF",
            selected_hover_color="#E0E0E0",
            unselected_color="#181818",
            unselected_hover_color="#2A2A2A",
            text_color="#FFFFFF",
            height=36,
            command=self._change_language,
        )
        seg_lang.set(self.cur_lang)
        seg_lang.pack(anchor="w", padx=14, pady=(0, 20))

        self.select_tab("aim")

    def _build_configs_tab(self):
        lbl_select = ctk.CTkLabel(
            self.tab_configs,
            text=self.t("cfg_list"),
            font=ctk.CTkFont(size=15, weight="bold"),
        )
        lbl_select.pack(anchor="w", padx=14, pady=(12, 4))

        available_cfgs = config_manager.get_available_configs()
        self.cfg_optionmenu = ctk.CTkOptionMenu(
            self.tab_configs,
            values=available_cfgs,
            fg_color="#181818",
            button_color="#252525",
            button_hover_color="#333333",
            text_color="#FFFFFF",
            dropdown_fg_color="#141414",
            height=38,
            corner_radius=8,
        )
        default_val = (
            self.current_cfg_name
            if self.current_cfg_name in available_cfgs
            else (available_cfgs[0] if available_cfgs else "default")
        )
        self.cfg_optionmenu.set(default_val)
        self.cfg_optionmenu.pack(anchor="w", padx=14, pady=(0, 12), fill="x")

        btn_frame1 = ctk.CTkFrame(self.tab_configs, fg_color="transparent")
        btn_frame1.pack(fill="x", padx=14, pady=4)

        btn_load = ctk.CTkButton(
            btn_frame1,
            text=self.t("cfg_load"),
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#FFFFFF",
            text_color="#000000",
            hover_color="#E0E0E0",
            height=36,
            corner_radius=8,
            command=self._load_selected_config,
        )
        btn_load.pack(side="left", expand=True, fill="x", padx=(0, 6))

        btn_save = ctk.CTkButton(
            btn_frame1,
            text=self.t("cfg_save"),
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#181818",
            text_color="#FFFFFF",
            hover_color="#2A2A2A",
            height=36,
            corner_radius=8,
            command=self._save_selected_config,
        )
        btn_save.pack(side="left", expand=True, fill="x", padx=(6, 0))

        btn_delete = ctk.CTkButton(
            self.tab_configs,
            text=self.t("cfg_delete"),
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#3A1212",
            text_color="#FF6B6B",
            hover_color="#521A1A",
            height=36,
            corner_radius=8,
            command=self._delete_selected_config,
        )
        btn_delete.pack(anchor="w", padx=14, pady=(8, 16), fill="x")

        ctk.CTkFrame(self.tab_configs, height=1, fg_color="#222222").pack(
            fill="x", padx=14, pady=12
        )

        lbl_new = ctk.CTkLabel(
            self.tab_configs,
            text=self.t("cfg_name"),
            font=ctk.CTkFont(size=15, weight="bold"),
        )
        lbl_new.pack(anchor="w", padx=14, pady=(4, 4))

        self.cfg_entry = ctk.CTkEntry(
            self.tab_configs,
            placeholder_text="my_config",
            fg_color="#141414",
            border_color="#252525",
            text_color="#FFFFFF",
            height=38,
            corner_radius=8,
        )
        self.cfg_entry.pack(anchor="w", padx=14, pady=(0, 10), fill="x")

        btn_create = ctk.CTkButton(
            self.tab_configs,
            text=self.t("cfg_create"),
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#181818",
            text_color="#FFFFFF",
            hover_color="#2A2A2A",
            height=36,
            corner_radius=8,
            command=self._create_new_config,
        )
        btn_create.pack(anchor="w", padx=14, pady=(0, 12), fill="x")

    def _load_selected_config(self):
        cfg_name = self.cfg_optionmenu.get()
        loaded_data = config_manager.load_config_file(cfg_name)
        for k, v in loaded_data.items():
            self.config[k] = v
        self.current_cfg_name = cfg_name
        self._reload_gui_tabs()

    def _save_selected_config(self):
        cfg_name = self.cfg_optionmenu.get()
        current_data = dict(self.config)
        config_manager.save_config_file(cfg_name, current_data)

    def _delete_selected_config(self):
        cfg_name = self.cfg_optionmenu.get()
        if cfg_name != "default":
            config_manager.delete_config_file(cfg_name)
            self.current_cfg_name = "default"
            self._reload_gui_tabs()

    def _create_new_config(self):
        new_name = self.cfg_entry.get().strip()
        if new_name:
            current_data = dict(self.config)
            config_manager.save_config_file(new_name, current_data)
            self.current_cfg_name = new_name
            self.cfg_entry.delete(0, "end")
            self._reload_gui_tabs()

    def _reload_gui_tabs(self):
        for tab in [
            self.tab_aim,
            self.tab_esp,
            self.tab_trigger,
            self.tab_recoil,
            self.tab_colors,
            self.tab_configs,
            self.tab_misc,
            self.tab_settings,
        ]:
            tab.destroy()
        self._create_tabs()
        self.select_tab("configs")

    def _change_language(self, new_lang):
        self.cur_lang = new_lang
        self.config["Language"] = new_lang

        for tab_id, lang_key in self.tabs_info:
            if tab_id in self.tabs_buttons:
                self.tabs_buttons[tab_id].configure(text=self.t(lang_key))

        self.btn_streamproof.configure(text=self.t("streamproof"))
        self._reload_gui_tabs()
        self.select_tab("settings")

    def select_tab(self, name):
        all_tabs = [
            self.tab_aim,
            self.tab_esp,
            self.tab_trigger,
            self.tab_recoil,
            self.tab_colors,
            self.tab_configs,
            self.tab_misc,
            self.tab_settings,
        ]
        for tab in all_tabs:
            tab.pack_forget()

        for tab_id, btn in self.tabs_buttons.items():
            if tab_id == name:
                btn.configure(
                    fg_color="#FFFFFF",
                    text_color="#000000",
                    hover_color="#E6E6E6",
                )
            else:
                btn.configure(
                    fg_color="#121212",
                    text_color="#A0A0A0",
                    hover_color="#252525",
                )

        getattr(self, f"tab_{name}").pack(
            fill="both", expand=True, padx=12, pady=12
        )

    def _add_switch(self, parent, text, key):
        switch = ctk.CTkSwitch(
            parent,
            text=text,
            font=ctk.CTkFont(size=15, weight="bold"),
            progress_color="#FFFFFF",
            button_color="#E0E0E0",
            button_hover_color="#FFFFFF",
            switch_width=48,
            switch_height=24,
            command=lambda: self.config.update({key: bool(switch.get() == 1)}),
        )
        if self.config.get(key, False):
            switch.select()
        switch.pack(anchor="w", pady=12, padx=14)

    def _add_slider(self, parent, text, key, min_v, max_v, is_float=False):
        lbl = ctk.CTkLabel(
            parent,
            text=f"{text}: {self.config.get(key, min_v)}",
            font=ctk.CTkFont(size=15, weight="bold"),
        )
        lbl.pack(anchor="w", padx=14, pady=(12, 2))

        def on_change(val):
            v = float(val) if is_float else int(val)
            lbl.configure(text=f"{text}: {round(v, 2) if is_float else v}")
            self.config.update({key: v})

        slider = ctk.CTkSlider(
            parent,
            from_=min_v,
            to=max_v,
            button_color="#FFFFFF",
            button_hover_color="#E0E0E0",
            progress_color="#FFFFFF",
            height=18,
            command=on_change,
        )
        slider.set(self.config.get(key, min_v))
        slider.pack(fill="x", padx=14, pady=(2, 12))

    def _add_keybinder(self, parent, text, key):
        lbl = ctk.CTkLabel(
            parent, text=text, font=ctk.CTkFont(size=15, weight="bold")
        )
        lbl.pack(anchor="w", padx=14, pady=(12, 4))

        btn = ctk.CTkButton(
            parent,
            text=self._get_key_name(self.config.get(key, 0)),
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="#181818",
            hover_color="#2A2A2A",
            text_color="#FFFFFF",
            height=38,
            width=140,
            corner_radius=8,
            border_width=1,
            border_color="#2A2A2A",
        )

        def capture():
            btn.configure(text=self.t("press_key"))
            time.sleep(0.15)
            while any(
                win32api.GetAsyncKeyState(k) & 0x8000 for k in range(1, 256)
            ):
                time.sleep(0.01)

            start_time = time.time()
            captured_key = None

            while time.time() - start_time < 10.0:
                for k in range(1, 256):
                    if win32api.GetAsyncKeyState(k) & 0x8000:
                        captured_key = k
                        break
                if captured_key:
                    break
                time.sleep(0.01)

            if captured_key:
                self.config.update({key: int(captured_key)})
                btn.configure(text=self._get_key_name(captured_key))
            else:
                btn.configure(
                    text=self._get_key_name(self.config.get(key, 0))
                )

        btn.configure(
            command=lambda: threading.Thread(
                target=capture, daemon=True
            ).start()
        )
        btn.pack(anchor="w", padx=14, pady=(0, 12))

    def _add_color_picker(self, parent, text, key):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", padx=14, pady=12)

        lbl = ctk.CTkLabel(
            frame, text=text, font=ctk.CTkFont(size=15, weight="bold")
        )
        lbl.pack(side="left")

        btn = ctk.CTkButton(
            frame,
            text=self.t("pick"),
            width=100,
            height=36,
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#FFFFFF",
            corner_radius=8,
        )

        def pick():
            color = colorchooser.askcolor(
                initialcolor=self.config.get(key, "#FFFFFF")
            )[1]
            if color:
                self.config.update({key: color})
                btn.configure(fg_color=color)

        btn.configure(command=pick, fg_color=self.config.get(key, "#222222"))
        btn.pack(side="right")

    def _get_key_name(self, code):
        return KeyNames.get(code, f"VK_{code}" if code else self.t("off"))

    def toggle_streamproof(self):
        self.is_streamproof = not self.is_streamproof
        hwnd_gui = user32.GetAncestor(self.winfo_id(), 2)
        if not hwnd_gui:
            hwnd_gui = self.winfo_id()

        hwnd_esp = win32gui.FindWindow(None, "ESP-Overlay")

        flag = WDA_EXCLUDEFROMCAPTURE if self.is_streamproof else WDA_NONE
        if hwnd_gui:
            SetWindowDisplayAffinity(hwnd_gui, flag)
        if hwnd_esp:
            SetWindowDisplayAffinity(hwnd_esp, flag)

    def _listen_hide_key(self):
        key_pressed = False
        while self.is_running:
            is_down = bool(win32api.GetAsyncKeyState(0x2D) & 0x8000)

            if is_down and not key_pressed:
                key_pressed = True
                if self.is_hidden:
                    self.attributes("-alpha", 1.0)
                    self.attributes("-topmost", True)
                    self.lift()
                    self.focus_force()
                    self.is_hidden = False
                else:
                    self.attributes("-alpha", 0.0)
                    self.is_hidden = True

            elif not is_down and key_pressed:
                key_pressed = False

            time.sleep(0.01)


def run_gui(config):
    app = MainGUI(config)
    app.mainloop()