import tkinter as tk
from tkinter import ttk, font
from PIL import Image, ImageTk
import rubymarshal.reader
import pypokedex
import requests
import io
import os
import threading
import time
import math
import sys
import webbrowser

# --- CONFIGURACIÓN ---
SAVE_FILE_PATH = r"C:\Users\nicog\Saved Games\Pokemon Z\Game.rxdata"
ICON_FILENAME = r"C:\Users\nicog\Documents\BACKUP\Visual Studio\PokemonHuB\ico.png"

# --- ESTÉTICA ---
BG_APP = "#121212"
BG_PANEL = "#1e1e1e"
BG_CARD = "#252525"
TEXT_MAIN = "#ffffff"
TEXT_DIM = "#ffffff"

# COLORES
DEF_X4 = "#ff3838"
DEF_X2 = "#ffdd59"
DEF_X0 = "#a55eea"
DEF_SAFE = "#26de81"

ATK_X4 = "#ff9ff3"
ATK_X2 = "#2ecc71"
ATK_NEUTRO = "#16191d"

STAT_COLORS = {
    "hp": "#2ecc71", "atk": "#e67e22", "def": "#f1c40f",
    "spa": "#3498db", "spd": "#9b59b6", "spe": "#e91e63"
}

TYPE_COLORS = {
    'normal': '#95afc0', 'fire': '#eb4d4b', 'water': '#4834d4', 'electric': '#f0932b',
    'grass': '#6ab04c', 'ice': '#7ed6df', 'fighting': "#da4621", 'poison': '#be2edd',
    'ground': '#f1c40f', 'flying': '#686de0', 'psychic': '#e056fd', 'bug': '#b8e994',
    'rock': "#BD5F42", 'ghost': "#470F58", 'dragon': '#30336b', 'steel': '#95afc0',
    'dark': "#041031", 'fairy': '#ffbe76'
}

TEXTS = {
    "es": {
        "title": "MI EQUIPO", "rival_title": "AMENAZA RIVAL", "rival_sub": "(Izq: Tipo 1 | Der: Tipo 2)",
        "clear": "LIMPIAR SELECCIÓN", "cheat_title": "ANÁLISIS DE COMBATE", "back": "⬅ VOLVER",
        "stat_hp": "Vida", "stat_atk": "Ataque", "stat_def": "Defensa",
        "stat_spa": "Atq. Esp.", "stat_spd": "Def. Esp.", "stat_spe": "Velocidad",
        "r_phys": "⚔️ PERFIL: FÍSICO. Usa ataques de contacto.",
        "r_spec": "🔮 PERFIL: ESPECIAL. Usa ataques a distancia.",
        "r_mix": "⚖️ PERFIL: MIXTO. Sirve para todo.",
        "r_glass": "⚡ ROL: Cañón de Cristal. Muy rápido pero frágil.",
        "r_tank": "🛡️ ROL: Tanque. Lento pero resistente.",
        "r_bal": "🏃 ROL: Equilibrado.",
        "r_best": "⭐ MEJOR CUALIDAD",
        "s_dead": "💀 LETAL", "s_weak": "⚠️ DÉBIL", "s_immune": "🛡️ INMUNE", "s_tank": "✅ TANQUE",
        "a_god": "🔥 DESTRUCTOR", "a_good": "⚔️ EFICAZ", "a_bad": "⛔ MALO", "a_immune": "⛔ NULO"
    },
    "en": {
        "title": "MY TEAM", "rival_title": "RIVAL THREAT", "rival_sub": "(L-Click: Type 1 | R-Click: Type 2)",
        "clear": "CLEAR SELECTION", "cheat_title": "COMBAT ANALYSIS", "back": "⬅ BACK",
        "stat_hp": "HP", "stat_atk": "Attack", "stat_def": "Defense",
        "stat_spa": "Sp. Atk", "stat_spd": "Sp. Def", "stat_spe": "Speed",
        "r_phys": "⚔️ PROFILE: PHYSICAL. Use contact moves.",
        "r_spec": "🔮 PROFILE: SPECIAL. Use ranged moves.",
        "r_mix": "⚖️ PROFILE: MIXED. Good at everything.",
        "r_glass": "⚡ ROLE: Glass Cannon. Fast but fragile.",
        "r_tank": "🛡️ ROLE: Tank. Slow but sturdy.",
        "r_bal": "🏃 ROLE: Balanced.",
        "r_best": "⭐ BEST STAT",
        "s_dead": "💀 FATAL", "s_weak": "⚠️ WEAK", "s_immune": "🛡️ IMMUNE", "s_tank": "✅ RESIST",
        "a_god": "🔥 GODLIKE", "a_good": "⚔️ EFFECTIVE", "a_bad": "⛔ BAD", "a_immune": "⛔ NO EFFECT"
    }
}

TYPE_CHART = {
    'normal': {'rock': 0.5, 'ghost': 0.0, 'steel': 0.5},
    'fire': {'fire': 0.5, 'water': 0.5, 'grass': 2.0, 'ice': 2.0, 'bug': 2.0, 'rock': 0.5, 'dragon': 0.5, 'steel': 2.0},
    'water': {'fire': 2.0, 'water': 0.5, 'grass': 0.5, 'ground': 2.0, 'rock': 2.0, 'dragon': 0.5},
    'grass': {'fire': 0.5, 'water': 2.0, 'grass': 0.5, 'poison': 0.5, 'ground': 2.0, 'flying': 0.5, 'bug': 0.5, 'rock': 2.0, 'dragon': 0.5, 'steel': 0.5},
    'electric': {'water': 2.0, 'grass': 0.5, 'electric': 0.5, 'ground': 0.0, 'flying': 2.0, 'dragon': 0.5},
    'ice': {'fire': 0.5, 'water': 0.5, 'grass': 2.0, 'ice': 0.5, 'ground': 2.0, 'flying': 2.0, 'dragon': 2.0, 'steel': 0.5},
    'fighting': {'normal': 2.0, 'ice': 2.0, 'poison': 0.5, 'flying': 0.5, 'psychic': 0.5, 'bug': 0.5, 'rock': 2.0, 'ghost': 0.0, 'dark': 2.0, 'steel': 2.0, 'fairy': 0.5},
    'poison': {'grass': 2.0, 'poison': 0.5, 'ground': 0.5, 'rock': 0.5, 'ghost': 0.5, 'steel': 0.0, 'fairy': 2.0},
    'ground': {'fire': 2.0, 'grass': 0.5, 'electric': 2.0, 'poison': 2.0, 'flying': 0.0, 'bug': 0.5, 'rock': 2.0, 'steel': 2.0},
    'flying': {'grass': 2.0, 'electric': 0.5, 'fighting': 2.0, 'bug': 2.0, 'rock': 0.5, 'steel': 0.5},
    'psychic': {'fighting': 2.0, 'poison': 2.0, 'psychic': 0.5, 'dark': 0.0, 'steel': 0.5},
    'bug': {'fire': 0.5, 'grass': 2.0, 'fighting': 0.5, 'poison': 0.5, 'flying': 0.5, 'psychic': 2.0, 'ghost': 0.5, 'dark': 2.0, 'steel': 0.5, 'fairy': 0.5},
    'rock': {'fire': 2.0, 'ice': 2.0, 'fighting': 0.5, 'ground': 0.5, 'flying': 2.0, 'bug': 2.0, 'steel': 0.5},
    'ghost': {'normal': 0.0, 'psychic': 2.0, 'ghost': 2.0, 'dark': 0.5},
    'dragon': {'dragon': 2.0, 'steel': 0.5, 'fairy': 0.0},
    'steel': {'fire': 0.5, 'water': 0.5, 'electric': 0.5, 'ice': 2.0, 'rock': 2.0, 'steel': 0.5, 'fairy': 2.0},
    'dark': {'fighting': 0.5, 'psychic': 2.0, 'ghost': 2.0, 'dark': 0.5, 'fairy': 0.5},
    'fairy': {'fire': 0.5, 'fighting': 2.0, 'poison': 0.5, 'dragon': 2.0, 'dark': 2.0, 'steel': 0.5}
}
ALL_TYPES = list(TYPE_COLORS.keys())
POKE_CACHE = {}

def get_single_effectiveness(atk, defense):
    if atk in TYPE_CHART and defense in TYPE_CHART[atk]:
        return TYPE_CHART[atk][defense]
    return 1.0

def get_dual_effectiveness(atk, def_list):
    mult = 1.0
    for d_type in def_list:
        if d_type: mult *= get_single_effectiveness(atk, d_type)
    return mult

def estimate_level_from_exp(exp):
    if exp <= 1: return 1
    level = int(math.pow(exp, 1/3))
    if level > 100: level = 100
    return level

# --- COMPONENTES VISUALES ---

class StatsView(tk.Frame):
    def __init__(self, parent, app_ref):
        super().__init__(parent, bg=BG_APP)
        self.app = app_ref
        
        header = tk.Frame(self, bg=BG_APP)
        header.pack(fill="x", pady=15, padx=20)
        self.btn_back = tk.Button(header, text=TEXTS[app_ref.lang]["back"], command=self.app.show_team, 
                  bg=BG_PANEL, fg=TEXT_MAIN, font=("Segoe UI", 10, "bold"), relief="flat")
        self.btn_back.pack(side="left")

        self.content = tk.Frame(self, bg=BG_APP)
        self.content.pack(fill="both", expand=True, padx=40)
        
        self.img_lbl = tk.Label(self.content, bg=BG_APP)
        self.img_lbl.pack(pady=10)
        
        self.name_lbl = tk.Label(self.content, text="", bg=BG_APP, fg=TEXT_MAIN, font=("Segoe UI", 26, "bold"))
        self.name_lbl.pack()
        
        self.bars_frame = tk.Frame(self.content, bg=BG_APP, pady=10)
        self.bars_frame.pack(fill="x")
        
        self.analysis_lbl = tk.Label(self.content, text="", bg=BG_PANEL, fg=TEXT_MAIN, 
                                     font=("Segoe UI", 11), justify="left", padx=15, pady=15, wraplength=450)
        self.analysis_lbl.pack(fill="x", pady=20)

        self.stat_widgets = {}
        self.stat_keys = ["hp", "atk", "def", "spa", "spd", "spe"]
        
        for key in self.stat_keys:
            row = tk.Frame(self.bars_frame, bg=BG_APP)
            row.pack(fill="x", pady=5)
            
            lbl_name = tk.Label(row, text="...", bg=BG_APP, fg=TEXT_DIM, width=12, anchor="w", font=("Segoe UI", 10))
            lbl_name.pack(side="left")
            
            canvas = tk.Canvas(row, height=15, bg="#333", highlightthickness=0)
            canvas.pack(side="left", fill="x", expand=True, padx=10)
            
            val_lbl = tk.Label(row, text="0", bg=BG_APP, fg="white", width=4, anchor="e", font=("Segoe UI", 10, "bold"))
            val_lbl.pack(side="right")
            
            self.stat_widgets[key] = (canvas, val_lbl, lbl_name)
        
        self.update_labels()

    def update_labels(self):
        self.btn_back.config(text=TEXTS[self.app.lang]["back"])
        t = TEXTS[self.app.lang]
        labels = [t["stat_hp"], t["stat_atk"], t["stat_def"], t["stat_spa"], t["stat_spd"], t["stat_spe"]]
        for i, key in enumerate(self.stat_keys):
            self.stat_widgets[key][2].config(text=labels[i])

    def load_pokemon(self, poke_data, sprite_img):
        self.name_lbl.config(text=poke_data['name_display'])
        if sprite_img: self.img_lbl.config(image=sprite_img) 
        
        real_stats = poke_data['real_stats']
        self.draw_real_stats(real_stats)
        self.analyze_role(real_stats)

    def draw_real_stats(self, stats):
        max_val = max(stats.values()) if stats else 100
        if max_val < 50: max_val = 50
        
        for key in self.stat_keys:
            canvas, lbl, _ = self.stat_widgets[key]
            val = stats.get(key, 0)
            lbl.config(text=str(val))
            
            canvas.delete("bar")
            w = canvas.winfo_width()
            if w < 10: w = 350
            bar_w = (val / (max_val * 1.1)) * w
            if bar_w > w: bar_w = w
            
            color = STAT_COLORS.get(key, "#ffffff")
            canvas.create_rectangle(0, 0, bar_w, 20, fill=color, width=0, tags="bar")

    def analyze_role(self, stats):
        atk, spa = stats.get('atk', 0), stats.get('spa', 0)
        spe = stats.get('spe', 0)
        defs, spd = stats.get('def', 0), stats.get('spd', 0)
        t = TEXTS[self.app.lang]
        analysis = []
        
        if atk > spa: analysis.append(t["r_phys"])
        elif spa > atk: analysis.append(t["r_spec"])
        else: analysis.append(t["r_mix"])
        
        avg_def = (defs + spd) / 2
        if spe > avg_def * 1.5: analysis.append(t["r_glass"])
        elif avg_def > spe * 1.5: analysis.append(t["r_tank"])
        else: analysis.append(t["r_bal"])

        stat_map = {
            'atk': t["stat_atk"], 'def': t["stat_def"], 
            'spa': t["stat_spa"], 'spd': t["stat_spd"], 
            'spe': t["stat_spe"], 'hp': t["stat_hp"]
        }
        stats_no_hp = {k: v for k, v in stats.items() if k != 'hp'}
        if stats_no_hp:
            best_stat = max(stats_no_hp, key=stats_no_hp.get)
            analysis.append(f"{t['r_best']}: {stat_map[best_stat]}.")

        self.analysis_lbl.config(text="\n\n".join(analysis))


class PokemonCard:
    def __init__(self, parent, index, app_ref):
        self.app = app_ref
        self.index = index
        
        self.frame = tk.Frame(parent, bg=BG_CARD, bd=0, cursor="hand2")
        self.frame.pack(fill="x", pady=6, padx=8)
        
        self.h_canvas = 85
        self.canvas = tk.Canvas(self.frame, height=self.h_canvas, bg=BG_CARD, highlightthickness=0, cursor="hand2")
        self.canvas.pack(fill="both", expand=True)
        
        self.data = None 
        self.sprite_img = None
        self.current_pid = None
        
        self.id_img = self.canvas.create_text(45, 42, text="?", fill="#444", font=("Arial", 20))
        self.text_name = self.canvas.create_text(90, 25, text="...", fill="white", anchor="w", font=("Segoe UI", 14, "bold"))
        self.text_info = self.canvas.create_text(90, 48, text="...", fill="#888", anchor="w", font=("Segoe UI", 10))
        
        self.lbl_atk = self.canvas.create_text(90, 68, text="", fill=TEXT_DIM, anchor="w", font=("Segoe UI", 9, "bold"))
        self.lbl_def = self.canvas.create_text(350, 42, text="", fill=TEXT_DIM, anchor="e", font=("Segoe UI", 12, "bold"))

        self.canvas.bind("<Configure>", self.on_resize)
        self.canvas.bind("<Button-1>", self.on_click)
        self.frame.bind("<Button-1>", self.on_click)

    def on_click(self, event):
        if self.data: self.app.show_stats_view(self.data, self.sprite_img)

    def on_resize(self, event):
        w = event.width
        self.canvas.coords(self.lbl_def, w - 20, 42)

    def update_data(self, poke_data):
        self.data = poke_data
        self.canvas.itemconfig(self.text_name, text=poke_data['name_display'])
        tipos_str = " / ".join([t.upper() for t in poke_data['types']])
        self.canvas.itemconfig(self.text_info, text=f"Lvl {poke_data['level']}  |  {tipos_str}")
        
        pid = poke_data['species_id']
        if self.current_pid != pid:
            self.current_pid = pid
            threading.Thread(target=self.fetch_sprite, args=(pid,)).start()

    def fetch_sprite(self, pid):
        # LOGS DE DETECTIVE
        print(f"[{self.index}] 🚀 Hilo de descarga iniciado para ID: {pid}", flush=True)
        
        # RETRASO ESTRATÉGICO AUMENTADO
        delay = 0.5 + (0.3 * self.index)
        time.sleep(delay) 
        
        try:
            url = f"https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/{pid}.png"
            print(f"[{self.index}] 📡 Conectando a: {url}", flush=True)
            
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(url, headers=headers, timeout=10)
            
            print(f"[{self.index}] 📨 Código de estado: {response.status_code}", flush=True)
            
            if response.status_code == 200:
                print(f"[{self.index}] ✅ Descarga OK. Procesando imagen...", flush=True)
                image = Image.open(io.BytesIO(response.content)).resize((75, 75), Image.Resampling.LANCZOS)
                self.sprite_img = ImageTk.PhotoImage(image)
                # Actualizar GUI
                self.canvas.after(0, lambda: self.canvas.create_image(45, 42, image=self.sprite_img))
                print(f"[{self.index}] 🎨 Imagen pintada en el Canvas.", flush=True)
            else:
                print(f"[{self.index}] ❌ ERROR: El servidor respondió con error.", flush=True)
        except Exception as e:
            print(f"[{self.index}] 💥 CRASH: {e}", flush=True)

    def highlight_threat(self, enemy_types):
        if not self.data or not enemy_types: 
            self.reset_highlight()
            return
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        self.canvas.delete("overlay") 

        t = TEXTS[self.app.lang]

        # 1. ATAQUE (Izquierda)
        best_atk_mult = 0.0
        for my_t in self.data['types']:
            eff = get_dual_effectiveness(my_t, enemy_types)
            if eff > best_atk_mult: best_atk_mult = eff
            
        col_atk, msg_atk = BG_CARD, ""
        if best_atk_mult >= 4.0:   col_atk, msg_atk = ATK_X4, t["a_god"] + " (x4)"
        elif best_atk_mult >= 2.0: col_atk, msg_atk = ATK_X2, t["a_good"] + " (x2)"
        elif best_atk_mult == 0.0: col_atk, msg_atk = ATK_NEUTRO, t["a_immune"]
        elif best_atk_mult <= 0.5: col_atk, msg_atk = ATK_NEUTRO, t["a_bad"]
        else: col_atk, msg_atk = ATK_NEUTRO, ""

        # 2. DEFENSA (Derecha)
        worst_def_mult = 0.0
        for enemy_t in enemy_types:
            dmg = get_dual_effectiveness(enemy_t, self.data['types'])
            if dmg > worst_def_mult: worst_def_mult = dmg
            
        col_def, msg_def = BG_CARD, ""
        if worst_def_mult >= 4.0:   col_def, msg_def = DEF_X4, t["s_dead"] + " (x4)"
        elif worst_def_mult >= 2.0: col_def, msg_def = DEF_X2, t["s_weak"] + " (x2)"
        elif worst_def_mult == 0.0: col_def, msg_def = DEF_X0, t["s_immune"]
        elif worst_def_mult <= 0.5 and worst_def_mult > 0: col_def, msg_def = DEF_SAFE, t["s_tank"]

        if best_atk_mult != 1.0 or (best_atk_mult == 1.0):
             self.canvas.create_rectangle(0, 0, w/2, h, fill=col_atk, outline="", tags="overlay")
        if worst_def_mult != 1.0:
            self.canvas.create_rectangle(w/2, 0, w, h, fill=col_def, outline="", tags="overlay")
            
        self.canvas.tag_lower("overlay")
        self.canvas.itemconfig(self.lbl_atk, text=msg_atk, fill="white")
        self.canvas.itemconfig(self.lbl_def, text=msg_def, fill="white")

    def reset_highlight(self):
        self.canvas.delete("overlay")
        self.canvas.itemconfig(self.lbl_atk, text="")
        self.canvas.itemconfig(self.lbl_def, text="")


class PokeApp:
    def open_github(self, event=None):
        webbrowser.open("https://github.com/xNeku")

    def __init__(self, root):
        self.root = root
        self.root.title("Poké-Analyst Z - V9.4 DEBUG")
        self.root.geometry("1100x750")
        self.root.configure(bg=BG_APP)
        
        # --- ICONO ---
        if os.path.exists(ICON_FILENAME):
            try:
                icon_img = tk.PhotoImage(file=ICON_FILENAME)
                self.root.iconphoto(False, icon_img)
                print(f"✅ Icono {ICON_FILENAME} cargado correctamente.", flush=True)
            except Exception as e:
                print(f"❌ Error cargando icono: {e}", flush=True)
        else:
            print(f"⚠️ No se encontró el archivo de icono: {ICON_FILENAME}", flush=True)
        
        self.lang = "es"
        self.last_mod_time = 0
        self.enemy_type_1 = None
        self.enemy_type_2 = None
        
        self.top_bar = tk.Frame(root, bg=BG_APP)
        self.top_bar.pack(fill="x", padx=20, pady=10)
        self.lang_btn = tk.Button(self.top_bar, text="ES | EN", command=self.toggle_lang, 
                                  bg=BG_PANEL, fg="white", relief="flat", font=("Segoe UI", 9, "bold"))
        self.lang_btn.pack(side="right")

        self.main_container = tk.Frame(root, bg=BG_APP)
        self.main_container.pack(fill="both", expand=True, padx=10, pady=5)

        self.left_panel_container = tk.Frame(self.main_container, bg=BG_APP)
        self.left_panel_container.pack(side="left", fill="both", expand=True)

        self.team_view = tk.Frame(self.left_panel_container, bg=BG_APP)
        self.team_view.pack(fill="both", expand=True)
        self.lbl_title = tk.Label(self.team_view, text=TEXTS[self.lang]["title"], bg=BG_APP, fg="white", font=("Segoe UI", 18, "bold"))
        self.lbl_title.pack(anchor="w", pady=(0, 15))
        self.cards = []
        for i in range(6):
            card = PokemonCard(self.team_view, i, self)
            self.cards.append(card)
            
        self.stats_view = StatsView(self.left_panel_container, self)

        self.right_panel = tk.Frame(self.main_container, bg=BG_PANEL, width=320)
        self.right_panel.pack(side="right", fill="y", padx=(20, 0))
        self.lbl_rival = tk.Label(self.right_panel, text=TEXTS[self.lang]["rival_title"], bg=BG_PANEL, fg="white", font=("Segoe UI", 14, "bold"))
        self.lbl_rival.pack(pady=(20, 5))
        self.lbl_enemy_status = tk.Label(self.right_panel, text="-", bg=BG_PANEL, fg="#aaa", font=("Segoe UI", 12))
        self.lbl_enemy_status.pack(pady=5)
        self.lbl_rival_sub = tk.Label(self.right_panel, text=TEXTS[self.lang]["rival_sub"], bg=BG_PANEL, fg="#666", font=("Arial", 8))
        self.lbl_rival_sub.pack()
        self.create_type_buttons()
        self.btn_clear = tk.Button(self.right_panel, text=TEXTS[self.lang]["clear"], command=self.reset_enemy, 
                                   bg="#333", fg="white", relief="flat", font=("Segoe UI", 9, "bold"))
        self.btn_clear.pack(fill="x", pady=15, padx=15)
        self.cheat_frame = tk.Frame(self.right_panel, bg="#2a2a2a", padx=10, pady=10)
        self.cheat_frame.pack(fill="both", expand=True, padx=15, pady=15)
        self.lbl_cheat = tk.Label(self.cheat_frame, text=TEXTS[self.lang]["cheat_title"], bg="#2a2a2a", fg="white", font=("Segoe UI", 10, "bold"))
        self.lbl_cheat.pack(anchor="w")
        self.cheat_text = tk.Text(self.cheat_frame, height=10, bg="#2a2a2a", fg="#ccc", font=("Segoe UI", 9), bd=0, wrap="word")
        self.cheat_text.pack(fill="both", expand=True, pady=5)
        # --- FOOTER / CREDITOS (PokeRat v1.0) ---
        self.footer_frame = tk.Frame(self.right_panel, bg=BG_PANEL)
        self.footer_frame.pack(side="bottom", fill="x", pady=20, padx=10)

        # Línea separadora estética
        tk.Frame(self.footer_frame, height=1, bg="#333").pack(fill="x", pady=(0, 10))

        # Nombre del Programa
        tk.Label(self.footer_frame, text="PokeRat v1.0", bg=BG_PANEL, fg="white", 
                 font=("Segoe UI", 9, "bold")).pack(anchor="e")

        # Licencia / Autor
        tk.Label(self.footer_frame, text="Official License © By N3KU", bg=BG_PANEL, fg="#666", 
                 font=("Segoe UI", 7)).pack(anchor="e")

        # Botón GitHub (Intenta cargar icono, si no usa texto)
        try:
            # Asegúrate de tener un archivo 'github.png' pequeño (20x20)
            gh_img_raw = Image.open("github.png").resize((20, 20), Image.Resampling.LANCZOS)
            self.gh_icon = ImageTk.PhotoImage(gh_img_raw)
            btn_gh = tk.Button(self.footer_frame, image=self.gh_icon, text=" xNeku", compound="left",
                               command=self.open_github, bg="#24292e", fg="white", relief="flat", 
                               cursor="hand2", font=("Segoe UI", 8))
        except:
            # Fallback si no hay imagen
            btn_gh = tk.Button(self.footer_frame, text="✪ GitHub: xNeku", 
                               command=self.open_github, bg="#24292e", fg="white", relief="flat", 
                               cursor="hand2", font=("Segoe UI", 8, "bold"))
        
        btn_gh.pack(anchor="e", pady=5)
        self.check_save_update()

    def toggle_lang(self):
        self.lang = "en" if self.lang == "es" else "es"
        t = TEXTS[self.lang]
        self.lbl_title.config(text=t["title"])
        self.lbl_rival.config(text=t["rival_title"])
        self.lbl_rival_sub.config(text=t["rival_sub"])
        self.btn_clear.config(text=t["clear"])
        self.lbl_cheat.config(text=t["cheat_title"])
        self.stats_view.update_labels()
        self.update_ui()

    def show_stats_view(self, poke_data, sprite_img):
        self.team_view.pack_forget()
        self.stats_view.pack(fill="both", expand=True)
        self.stats_view.load_pokemon(poke_data, sprite_img)

    def show_team(self):
        self.stats_view.pack_forget()
        self.team_view.pack(fill="both", expand=True)

    def create_type_buttons(self):
        grid = tk.Frame(self.right_panel, bg=BG_PANEL)
        grid.pack(fill="x", padx=15)
        r, c = 0, 0
        for t in ALL_TYPES:
            btn = tk.Button(grid, text=t.upper(), bg=TYPE_COLORS[t], fg="white", font=("Segoe UI", 8, "bold"), width=8, relief="flat")
            btn.grid(row=r, column=c, padx=3, pady=3)
            btn.bind("<Button-1>", lambda e, x=t: self.set_type_1(x))
            btn.bind("<Button-3>", lambda e, x=t: self.set_type_2(x))
            c += 1
            if c > 2: c = 0; r += 1

    def set_type_1(self, t):
        self.enemy_type_1 = t
        if self.enemy_type_2 == t: self.enemy_type_2 = None
        self.update_ui()

    def set_type_2(self, t):
        self.enemy_type_2 = t
        if self.enemy_type_1 == t: self.enemy_type_1 = None
        self.update_ui()

    def reset_enemy(self):
        self.enemy_type_1 = None
        self.enemy_type_2 = None
        self.update_ui()

    def update_ui(self):
        t1 = self.enemy_type_1.upper() if self.enemy_type_1 else "?"
        t2 = self.enemy_type_2.upper() if self.enemy_type_2 else ""
        self.lbl_enemy_status.config(text=f"{t1}" + (f" / {t2}" if t2 else ""))
        enemy_list = [t for t in [self.enemy_type_1, self.enemy_type_2] if t]
        for card in self.cards:
            if enemy_list: card.highlight_threat(enemy_list)
            else: card.reset_highlight()
        self.update_cheat_sheet(enemy_list)

    def update_cheat_sheet(self, enemy_list):
        self.cheat_text.delete("1.0", tk.END)
        if not enemy_list: return
        t = TEXTS[self.lang]
        weak_4x, weak_2x, resist_05x, resist_025x, immune_0x = [], [], [], [], []
        for atk_type in ALL_TYPES:
            eff = get_dual_effectiveness(atk_type, enemy_list)
            if eff >= 4.0: weak_4x.append(atk_type.upper())
            elif eff >= 2.0: weak_2x.append(atk_type.upper())
            elif eff == 0.0: immune_0x.append(atk_type.upper())
            elif eff <= 0.25: resist_025x.append(atk_type.upper())
            elif eff <= 0.5: resist_05x.append(atk_type.upper())
        self.insert_cheat_line(t["s_dead"] + " (x4):", weak_4x, DEF_X4)
        self.insert_cheat_line(t["s_weak"] + " (x2):", weak_2x, DEF_X2)
        self.cheat_text.insert(tk.END, "\n")
        self.insert_cheat_line(t["s_immune"] + " (x0):", immune_0x, DEF_X0)
        self.insert_cheat_line(t["s_tank"] + " (x0.5):", resist_05x, DEF_SAFE)

    def insert_cheat_line(self, label, types_list, color):
        if not types_list: return
        self.cheat_text.tag_config(label, foreground=color, font=("Segoe UI", 9, "bold"))
        self.cheat_text.insert(tk.END, label + "\n", label)
        self.cheat_text.insert(tk.END, ", ".join(types_list) + "\n")

    def check_save_update(self):
        if os.path.exists(SAVE_FILE_PATH):
            try:
                mt = os.path.getmtime(SAVE_FILE_PATH)
                if mt != self.last_mod_time:
                    self.last_mod_time = mt
                    self.load_save()
            except: pass
        self.root.after(2000, self.check_save_update)

    def load_save(self):
        print("📂 Leyendo archivo de guardado...", flush=True)
        try:
            with open(SAVE_FILE_PATH, "rb") as f:
                data = rubymarshal.reader.load(f)
                party = None
                if hasattr(data, "attributes") and "@party" in data.attributes: party = data.attributes["@party"]
                elif isinstance(data, list):
                    for obj in data:
                        if hasattr(obj, "attributes") and "@party" in obj.attributes:
                            party = obj.attributes["@party"]
                            break
                if not party: return

                for i, p_obj in enumerate(party):
                    if i >= 6: break
                    print(f"   ➤ Procesando Pokémon #{i}...", flush=True) # DEBUG
                    attrs = p_obj.attributes
                    pid = attrs.get("@species", 0)
                    try: name = attrs.get("@name", b"???").decode('utf-8')
                    except: name = str(attrs.get("@name"))
                    exp = attrs.get("@exp", 0)
                    level = attrs.get("@level", 0) or estimate_level_from_exp(exp)
                    real_stats = {
                        'hp': attrs.get('@totalhp', 0), 'atk': attrs.get('@attack', 0),
                        'def': attrs.get('@defense', 0), 'spa': attrs.get('@spatk', 0),
                        'spd': attrs.get('@spdef', 0), 'spe': attrs.get('@speed', 0)
                    }
                    if pid in POKE_CACHE: real_name, types = POKE_CACHE[pid]
                    else:
                        try:
                            p_api = pypokedex.get(dex=pid)
                            types = p_api.types
                            real_name = p_api.name.capitalize()
                            POKE_CACHE[pid] = (real_name, types)
                        except: types, real_name = ['normal'], "???"
                    self.cards[i].update_data({
                        'species_id': pid, 'name_display': f"{name} ({real_name})",
                        'level': level, 'types': types, 'real_stats': real_stats
                    })
        except Exception as e: print(f"Error cargando save: {e}", flush=True)

if __name__ == "__main__":
    root = tk.Tk()
    app = PokeApp(root)
    root.mainloop()