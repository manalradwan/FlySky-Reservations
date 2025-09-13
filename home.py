import tkinter as tk
from tkinter import ttk
from booking import BookingPage
from reservations import ReservationsPage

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

def apply_button_hover_effects(button, style_name):
    """Apply hover effects to buttons"""
    def on_enter(event):
        if style_name == "Primary.TButton":
            button.configure(bg="#1E5F7A")
        elif style_name == "Secondary.TButton":
            button.configure(bg="#2D5A87")
        elif style_name == "Danger.TButton":
            button.configure(bg="#C73E1D")
        elif style_name == "Success.TButton":
            button.configure(bg="#05B884")
    
    def on_leave(event):
        if style_name == "Primary.TButton":
            button.configure(bg=ColorTheme.BUTTON_PRIMARY)
        elif style_name == "Secondary.TButton":
            button.configure(bg=ColorTheme.BUTTON_SECONDARY)
        elif style_name == "Danger.TButton":
            button.configure(bg=ColorTheme.BUTTON_DANGER)
        elif style_name == "Success.TButton":
            button.configure(bg=ColorTheme.BUTTON_SUCCESS)
    
    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)

class HomePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=ColorTheme.BACKGROUND_COLOR)
        self.controller = controller
        
        # Configure grid weights
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Welcome section
        welcome_frame = tk.Frame(self, bg=ColorTheme.BACKGROUND_COLOR)
        welcome_frame.grid(row=0, column=0, pady=(40, 20), sticky="ew")
        welcome_frame.grid_columnconfigure(0, weight=1)
        
        # Welcome title
        welcome_title = tk.Label(
            welcome_frame,
            text="Welcome to FlySky Reservations",
            font=("Arial", 32, "bold"),
            fg=ColorTheme.TEXT_PRIMARY,
            bg=ColorTheme.BACKGROUND_COLOR
        )
        welcome_title.grid(row=0, column=0, pady=(0, 10))
        
        # Welcome subtitle
        welcome_subtitle = tk.Label(
            welcome_frame,
            text="Book your flights and manage your reservations with our simple and intuitive system.",
            font=("Arial", 16),
            fg=ColorTheme.TEXT_SECONDARY,
            bg=ColorTheme.BACKGROUND_COLOR
        )
        welcome_subtitle.grid(row=1, column=0, pady=(0, 20))

        # Cards container
        cards_frame = tk.Frame(self, bg=ColorTheme.BACKGROUND_COLOR)
        cards_frame.grid(row=1, column=0, padx=50, pady=20, sticky="nsew")
        cards_frame.grid_columnconfigure(0, weight=1)
        cards_frame.grid_columnconfigure(1, weight=1)
        cards_frame.grid_rowconfigure(0, weight=1)

        # Book Flight Card
        self.create_book_flight_card(cards_frame, controller)
        
        # View Reservations Card
        self.create_view_reservations_card(cards_frame, controller)

        # Footer info frame
        info_frame = tk.Frame(self, bg=ColorTheme.BACKGROUND_COLOR)
        info_frame.grid(row=2, column=0, pady=(0, 40), sticky="ew")
        
        features_text = tk.Label(
            info_frame,
            text="Features: Flight Booking • Reservation Management • Easy Cancellation • 24/7 Support",
            font=("Arial", 12),
            fg=ColorTheme.TEXT_SECONDARY,
            bg=ColorTheme.BACKGROUND_COLOR
        )
        features_text.pack(pady=10)
    
    def create_book_flight_card(self, parent, controller):
        """Create the Book a Flight card"""
        card_frame = tk.Frame(
            parent, 
            bg=ColorTheme.CARD_BACKGROUND, 
            relief="solid", 
            bd=1,
            highlightbackground=ColorTheme.PRIMARY_LIGHT,
            highlightthickness=1
        )
        card_frame.grid(row=0, column=0, padx=(0, 15), sticky="nsew")
        card_frame.grid_rowconfigure(1, weight=1)
        card_frame.grid_columnconfigure(0, weight=1)
        
        # Icon container
        icon_frame = tk.Frame(card_frame, bg=ColorTheme.CARD_BACKGROUND)
        icon_frame.grid(row=0, column=0, pady=(30, 20))
        
        # Airplane icon circle
        icon_circle = tk.Frame(
            icon_frame, 
            bg=ColorTheme.PRIMARY_LIGHT, 
            width=80, 
            height=80,
            relief="flat"
        )
        icon_circle.pack()
        icon_circle.pack_propagate(False)
        
        # Airplane icon
        airplane_icon = tk.Label(
            icon_circle,
            text="✈",
            font=("Arial", 30),
            fg=ColorTheme.PRIMARY_BLUE,
            bg=ColorTheme.PRIMARY_LIGHT
        )
        airplane_icon.pack(expand=True)
        
        # Card content
        content_frame = tk.Frame(card_frame, bg=ColorTheme.CARD_BACKGROUND)
        content_frame.grid(row=1, column=0, padx=30, pady=(0, 30), sticky="nsew")
        content_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        title = tk.Label(
            content_frame,
            text="Book a Flight",
            font=("Arial", 20, "bold"),
            fg=ColorTheme.TEXT_PRIMARY,
            bg=ColorTheme.CARD_BACKGROUND
        )
        title.grid(row=0, column=0, pady=(0, 15))
        
        # Description
        description = tk.Label(
            content_frame,
            text="Reserve your next flight by providing your details and flight information.",
            font=("Arial", 12),
            fg=ColorTheme.TEXT_SECONDARY,
            bg=ColorTheme.CARD_BACKGROUND,
            wraplength=250,
            justify="center"
        )
        description.grid(row=1, column=0, pady=(0, 25))
        
        # Button
        book_btn = tk.Button(
            content_frame,
            text="Book Flight",
            font=("Arial", 12, "bold"),
            fg=ColorTheme.BUTTON_TEXT,
            bg=ColorTheme.BUTTON_PRIMARY,
            relief="flat",
            padx=30,
            pady=12,
            cursor="hand2",
            command=lambda: controller.show_frame(BookingPage)
        )
        book_btn.grid(row=2, column=0)
        apply_button_hover_effects(book_btn, "Primary.TButton")
    
    def create_view_reservations_card(self, parent, controller):
        """Create the View Reservations card"""
        card_frame = tk.Frame(
            parent, 
            bg=ColorTheme.CARD_BACKGROUND, 
            relief="solid", 
            bd=1,
            highlightbackground=ColorTheme.PRIMARY_LIGHT,
            highlightthickness=1
        )
        card_frame.grid(row=0, column=1, padx=(15, 0), sticky="nsew")
        card_frame.grid_rowconfigure(1, weight=1)
        card_frame.grid_columnconfigure(0, weight=1)
        
        # Icon container
        icon_frame = tk.Frame(card_frame, bg=ColorTheme.CARD_BACKGROUND)
        icon_frame.grid(row=0, column=0, pady=(30, 20))
        
        # List icon circle
        icon_circle = tk.Frame(
            icon_frame, 
            bg=ColorTheme.PRIMARY_LIGHT, 
            width=80, 
            height=80,
            relief="flat"
        )
        icon_circle.pack()
        icon_circle.pack_propagate(False)
        
        # List icon
        list_icon = tk.Label(
            icon_circle,
            text="📋",
            font=("Arial", 30),
            fg=ColorTheme.PRIMARY_BLUE,
            bg=ColorTheme.PRIMARY_LIGHT
        )
        list_icon.pack(expand=True)
        
        # Card content
        content_frame = tk.Frame(card_frame, bg=ColorTheme.CARD_BACKGROUND)
        content_frame.grid(row=1, column=0, padx=30, pady=(0, 30), sticky="nsew")
        content_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        title = tk.Label(
            content_frame,
            text="View Reservations",
            font=("Arial", 20, "bold"),
            fg=ColorTheme.TEXT_PRIMARY,
            bg=ColorTheme.CARD_BACKGROUND
        )
        title.grid(row=0, column=0, pady=(0, 15))
        
        # Description
        description = tk.Label(
            content_frame,
            text="Manage your existing reservations, view details, edit or cancel if needed.",
            font=("Arial", 12),
            fg=ColorTheme.TEXT_SECONDARY,
            bg=ColorTheme.CARD_BACKGROUND,
            wraplength=250,
            justify="center"
        )
        description.grid(row=1, column=0, pady=(0, 25))
        
        # Button
        view_btn = tk.Button(
            content_frame,
            text="View Reservations",
            font=("Arial", 12, "bold"),
            fg=ColorTheme.BUTTON_TEXT,
            bg=ColorTheme.BUTTON_PRIMARY,
            relief="flat",
            padx=30,
            pady=12,
            cursor="hand2",
            command=lambda: controller.show_frame(ReservationsPage)
        )
        view_btn.grid(row=2, column=0)
        apply_button_hover_effects(view_btn, "Primary.TButton")
