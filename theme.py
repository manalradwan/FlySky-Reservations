# FlySky Reservations Color Theme and Styling Configuration

class ColorTheme:
    # --- Modern Slate/Charcoal Bespoke Theme Palette ---
    BG_DARK = "#13171F"         # Refined slate-charcoal background
    BG_CARD = "#1C222D"         # Softer, elevated surface color for cards
    BG_CARD_LIGHT = "#242B38"   # Softer slate container for input boxes, headers
    ALT_ROW_BG = "#171D27"      # Subtle alternate table row background
    
    # --- Warm Champagne Gold / Amber Accents ---
    ACCENT_GOLD = "#D97706"     # Primary Warm Champagne Gold Accent
    ACCENT_AMBER = "#EAB308"    # Secondary Amber/Light Gold Accent
    ACCENT_INDIGO = "#6366F1"   # Soft Indigo for secondary stats
    
    # Backward compatibility aliases
    ACCENT_CYAN = ACCENT_GOLD
    ACCENT_SKY = ACCENT_AMBER
    
    # --- Statuses ---
    SUCCESS = "#10B981"         # Muted Emerald Success
    DANGER = "#EF4444"          # Soft Coral Danger
    WARNING = "#F59E0B"         # Muted Amber Warning
    
    # --- Typography & Borders ---
    TEXT_PRIMARY = "#F1F5F9"    # Off-white / Cream
    TEXT_SECONDARY = "#94A3B8"  # Softer slate gray text
    BORDER = "#2D3748"          # Softer low-opacity borders
    BORDER_GLOW = "#D97706"     # Champagne Gold border glow on focus/hover
    
    # --- Fonts ---
    FONT_TITLE = ("Outfit", 26, "bold")
    FONT_HEADER = ("Outfit", 18, "bold")
    FONT_SUBHEADER = ("Outfit", 14, "bold")
    FONT_BODY_BOLD = ("Outfit", 11, "bold")
    FONT_BODY = ("Outfit", 11)
    FONT_SMALL = ("Outfit", 9)

def style_treeview(style):
    """Style the ttk.Treeview widget to match the slate/gold dashboard theme"""
    style.theme_use("clam")
    
    # Main tree view colors
    style.configure(
        "Treeview",
        background=ColorTheme.BG_CARD,
        foreground=ColorTheme.TEXT_PRIMARY,
        fieldbackground=ColorTheme.BG_CARD,
        rowheight=36,
        font=ColorTheme.FONT_BODY,
        borderwidth=0
    )
    
    # Column Header styling
    style.configure(
        "Treeview.Heading",
        background=ColorTheme.BG_DARK,
        foreground=ColorTheme.ACCENT_GOLD,
        font=ColorTheme.FONT_BODY_BOLD,
        borderwidth=0,
        relief="flat",
        padding=(10, 8)
    )
    
    # Selection mapping
    style.map(
        "Treeview",
        background=[("selected", ColorTheme.ACCENT_GOLD)],
        foreground=[("selected", "#FFFFFF")]
    )
    
    # Header hover state
    style.map(
        "Treeview.Heading",
        background=[("active", ColorTheme.BG_CARD_LIGHT)],
        foreground=[("active", ColorTheme.ACCENT_AMBER)]
    )
