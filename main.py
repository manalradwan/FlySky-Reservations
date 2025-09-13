import tkinter as tk
from tkinter import ttk
from database import init_db
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from edit_reservation import EditPage

# FlySky Reservations Color Theme
class ColorTheme:
    """FlySky Reservations color theme"""
    
    # Primary Colors - FlySky Blue
    PRIMARY_BLUE = "#2563EB"      # FlySky main blue
    PRIMARY_DARK = "#1D4ED8"      # Darker blue for headers
    PRIMARY_LIGHT = "#DBEAFE"     # Light blue for backgrounds
    
    # Secondary Colors
    SECONDARY_BLUE = "#3B82F6"    # Secondary blue
    ACCENT_COLOR = "#EF4444"      # Red accent for important actions
    SUCCESS_COLOR = "#10B981"     # Green for success messages
    WARNING_COLOR = "#F59E0B"     # Yellow for warnings
    
    # Neutral Colors
    BACKGROUND_COLOR = "#F8FAFC"  # Very light gray background
    CARD_BACKGROUND = "#FFFFFF"   # Pure white for cards/forms
    TEXT_PRIMARY = "#1E293B"      # Dark text
    TEXT_SECONDARY = "#64748B"    # Gray text
    BORDER_COLOR = "#E2E8F0"      # Light border
    
    # Button Colors
    BUTTON_PRIMARY = PRIMARY_BLUE
    BUTTON_SECONDARY = SECONDARY_BLUE
    BUTTON_DANGER = ACCENT_COLOR
    BUTTON_SUCCESS = SUCCESS_COLOR
    BUTTON_TEXT = "#FFFFFF"       # White text on buttons
    
    # Navigation Colors
    NAV_BACKGROUND = PRIMARY_BLUE
    NAV_TEXT = "#FFFFFF"

def apply_theme():
    """Apply the color theme to tkinter styles"""
    style = ttk.Style()
    
    # Configure main styles
    style.configure("Title.TLabel", 
                   font=("Arial", 20, "bold"),
                   foreground=ColorTheme.PRIMARY_DARK,
                   background=ColorTheme.BACKGROUND_COLOR)
    
    style.configure("Header.TLabel",
                   font=("Arial", 16, "bold"),
                   foreground=ColorTheme.PRIMARY_DARK,
                   background=ColorTheme.BACKGROUND_COLOR)
    
    style.configure("Subheader.TLabel",
                   font=("Arial", 12, "bold"),
                   foreground=ColorTheme.TEXT_PRIMARY,
                   background=ColorTheme.BACKGROUND_COLOR)
    
    # Button styles
    style.configure("Primary.TButton",
                   font=("Arial", 10, "bold"),
                   foreground=ColorTheme.BUTTON_TEXT,
                   background=ColorTheme.BUTTON_PRIMARY,
                   borderwidth=0,
                   focuscolor="none")
    
    style.configure("Secondary.TButton",
                   font=("Arial", 10, "bold"),
                   foreground=ColorTheme.BUTTON_TEXT,
                   background=ColorTheme.BUTTON_SECONDARY,
                   borderwidth=0,
                   focuscolor="none")
    
    style.configure("Danger.TButton",
                   font=("Arial", 10, "bold"),
                   foreground=ColorTheme.BUTTON_TEXT,
                   background=ColorTheme.BUTTON_DANGER,
                   borderwidth=0,
                   focuscolor="none")
    
    style.configure("Success.TButton",
                   font=("Arial", 10, "bold"),
                   foreground=ColorTheme.BUTTON_TEXT,
                   background=ColorTheme.BUTTON_SUCCESS,
                   borderwidth=0,
                   focuscolor="none")
    
    # Entry styles
    style.configure("Custom.TEntry",
                   fieldbackground=ColorTheme.CARD_BACKGROUND,
                   borderwidth=1,
                   relief="solid",
                   bordercolor=ColorTheme.BORDER_COLOR)
    
    # Frame styles
    style.configure("Card.TFrame",
                   background=ColorTheme.CARD_BACKGROUND,
                   relief="solid",
                   borderwidth=1,
                   bordercolor=ColorTheme.BORDER_COLOR)
    
    style.configure("Main.TFrame",
                   background=ColorTheme.BACKGROUND_COLOR)
    
    # Treeview styles
    style.configure("Custom.Treeview",
                   background=ColorTheme.CARD_BACKGROUND,
                   foreground=ColorTheme.TEXT_PRIMARY,
                   fieldbackground=ColorTheme.CARD_BACKGROUND,
                   borderwidth=1,
                   relief="solid")
    
    style.configure("Custom.Treeview.Heading",
                   background=ColorTheme.PRIMARY_LIGHT,
                   foreground=ColorTheme.PRIMARY_DARK,
                   font=("Arial", 10, "bold"),
                   relief="flat")

def configure_window_colors(window):
    """Configure window background colors"""
    window.configure(bg=ColorTheme.BACKGROUND_COLOR)


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("FlySky Reservations")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        
        # Apply theme and colors
        apply_theme()
        configure_window_colors(self)
        
        # Create navigation bar
        self.create_navigation_bar()
        
        # Main container
        self.container = tk.Frame(self, bg=ColorTheme.BACKGROUND_COLOR)
        self.container.pack(fill="both", expand=True, padx=0, pady=0)
        self.container.columnconfigure(0, weight=1)
        self.container.rowconfigure(0, weight=1)

        self.frames = {}
        self.current_page = None
        
        for F in (HomePage, BookingPage, ReservationsPage, EditPage):
            page = F(parent=self.container, controller=self)
            self.frames[F] = page
            page.grid(row=0, column=0, sticky="nsew")

        self.show_frame(HomePage)
    
    def create_navigation_bar(self):
        """Create the top navigation bar"""
        nav_frame = tk.Frame(self, bg=ColorTheme.NAV_BACKGROUND, height=70)
        nav_frame.pack(fill="x", padx=0, pady=0)
        nav_frame.pack_propagate(False)
        
        # Logo and title section
        logo_frame = tk.Frame(nav_frame, bg=ColorTheme.NAV_BACKGROUND)
        logo_frame.pack(side="left", padx=20, pady=15)
        
        # Airplane icon (using text symbol)
        logo_icon = tk.Label(
            logo_frame,
            text="✈",
            font=("Arial", 20),
            fg=ColorTheme.NAV_TEXT,
            bg=ColorTheme.NAV_BACKGROUND
        )
        logo_icon.pack(side="left", padx=(0, 10))
        
        # Logo text
        logo_text = tk.Label(
            logo_frame,
            text="FlySky Reservations",
            font=("Arial", 18, "bold"),
            fg=ColorTheme.NAV_TEXT,
            bg=ColorTheme.NAV_BACKGROUND
        )
        logo_text.pack(side="left")
        
        # Navigation menu
        nav_menu_frame = tk.Frame(nav_frame, bg=ColorTheme.NAV_BACKGROUND)
        nav_menu_frame.pack(side="right", padx=20, pady=15)
        
        # Navigation buttons
        self.nav_buttons = {}
        nav_items = [
            ("Home", HomePage, "🏠"),
            ("Book Flight", BookingPage, "✈"),
            ("View Reservations", ReservationsPage, "📋")
        ]
        
        for text, page_class, icon in nav_items:
            btn = tk.Button(
                nav_menu_frame,
                text=f"{icon} {text}",
                font=("Arial", 12),
                fg=ColorTheme.NAV_TEXT,
                bg=ColorTheme.NAV_BACKGROUND,
                relief="flat",
                bd=0,
                padx=15,
                pady=8,
                cursor="hand2",
                command=lambda p=page_class: self.show_frame(p)
            )
            btn.pack(side="left", padx=5)
            self.nav_buttons[page_class] = btn
            
            # Add hover effect
            def create_hover_effect(button):
                def on_enter(event):
                    button.configure(bg="#1D4ED8")
                def on_leave(event):
                    button.configure(bg=ColorTheme.NAV_BACKGROUND)
                button.bind("<Enter>", on_enter)
                button.bind("<Leave>", on_leave)
            
            create_hover_effect(btn)
    
    def update_navigation_state(self, active_page):
        """Update navigation button states"""
        for page_class, button in self.nav_buttons.items():
            if page_class == active_page:
                button.configure(bg="#1D4ED8", relief="solid", bd=1)
            else:
                button.configure(bg=ColorTheme.NAV_BACKGROUND, relief="flat", bd=0)

    def show_frame(self, page_class):
        frame = self.frames[page_class]
        frame.tkraise()
        self.current_page = page_class
        self.update_navigation_state(page_class)


if __name__ == "__main__":
    init_db()  # Initialize the database first
    app = App()
    app.mainloop()
