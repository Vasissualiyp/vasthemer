
import matplotlib.pyplot as plt
import numpy as np
import json
import os
from IPython.display import display

# Updated path to match the JSON file we created
colors_file = os.path.expanduser("~/.stylix-colors.json")

def load_stylix_colors():
    with open(colors_file, 'r') as f:
        return json.load(f)

class PltTheme():
    def __init__(self, alpha, maincolor, secondcolor, bgcolor):
        self.alpha = alpha
        self.maincolor = maincolor
        self.secondcolor = secondcolor
        self.bgcolor = bgcolor

def set_theme(theme_name):
    colors = load_stylix_colors()
    
    # Stylix mapping: 
    # base00 = Background, base05 = Foreground, base08 = Red/Accent
    fg = f"#{colors['base05']}"
    bg = f"#{colors['base00']}"
    accent = f"#{colors['base08']}"

    if theme_name == "stylix":
        theme = PltTheme(1, fg, accent, bg)
    elif theme_name == "stylix_transparent":
        theme = PltTheme(0, fg, accent, "none")
    else:
        # Fallback to your original logic
        theme = PltTheme(1, "#000000", "#ff0000", "#ffffff")

    # Global rcParams updates
    plt.rcParams.update({
        "xtick.direction": "in",
        "ytick.direction": "in",
        "axes.edgecolor": theme.maincolor,
        "xtick.color": theme.maincolor,
        "ytick.color": theme.maincolor,
        "axes.facecolor": theme.bgcolor,
        "text.color": theme.maincolor,
        "axes.labelcolor": theme.maincolor, # This handles X and Y axis labels
        "legend.edgecolor": theme.maincolor,
        # Set the default color cycle to use Stylix accents (base08-base0F)
        "axes.prop_cycle": plt.cycler(color=[f"#{colors[f'base0{i:X}']}" for i in range(8, 16)])
    })
    
    return theme
