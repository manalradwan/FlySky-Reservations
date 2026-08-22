import tkinter as tk
from tkinter import ttk
import customtkinter as ctk
from database import init_db
from theme import ColorTheme, style_treeview
from home import HomePage
from booking import BookingPage
from reservations import ReservationsPage
from edit_reservation import EditPage
from components import VectorIcon, ToastNotification

# Set global CustomTkinter appearance and theme settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("FlySky Reservations - Premium Flight Management")
        self.geometry("1200x800")
        self.minsize(1050, 750)
        
        # Configure layout weights
        self.grid_rowconfigure(1, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # Style standard ttk components (like Treeview)
        self.style = ttk.Style()
        style_treeview(self.style)
        
        # Create navigation bar
        self.create_navigation_bar()
        
        # Main content area container
        self.container = ctk.CTkFrame(self, fg_color=ColorTheme.BG_DARK, corner_radius=0)
        self.container.grid(row=1, column=0, sticky="nsew", padx=0, pady=0)
        
        self.frames = {}
        self.current_page = None
        
        # Initialize and build views
        for F in (HomePage, BookingPage, ReservationsPage, EditPage):
            page = F(parent=self.container, controller=self)
            self.frames[F] = page
            # Keep them initialized but not positioned yet (handled by transitions)
            
        # Display home page initially without animation
        self.show_frame(HomePage, animate=False)

    def create_navigation_bar(self):
        """Create a top navigation bar with glowing highlights and custom vector logos"""
        self.nav_frame = ctk.CTkFrame(
            self, 
            fg_color=ColorTheme.BG_CARD, 
            height=75, 
            corner_radius=0,
            border_color=ColorTheme.BORDER,
            border_width=1
        )
        self.nav_frame.grid(row=0, column=0, sticky="ew")
        self.nav_frame.grid_propagate(False)
        self.nav_frame.grid_columnconfigure(1, weight=1)
        self.nav_frame.grid_rowconfigure(0, weight=1)
        
        # Logo section container
        logo_frame = ctk.CTkFrame(self.nav_frame, fg_color="transparent")
        logo_frame.grid(row=0, column=0, padx=25, sticky="w")
        
        # Glowing cyan vector plane icon
        self.logo_icon = VectorIcon(logo_frame, "airplane", size=30, color=ColorTheme.ACCENT_CYAN, bg_color=ColorTheme.BG_CARD)
        self.logo_icon.pack(side="left", padx=(0, 12))
        
        # Logo title label
        logo_text = ctk.CTkLabel(
            logo_frame,
            text="FlySky",
            font=("Outfit", 20, "bold"),
            text_color=ColorTheme.TEXT_PRIMARY
        )
        logo_text.pack(side="left")
        
        logo_subtext = ctk.CTkLabel(
            logo_frame,
            text=" RESERVATIONS",
            font=("Outfit", 12, "bold"),
            text_color=ColorTheme.ACCENT_CYAN
        )
        logo_subtext.pack(side="left", pady=(3, 0))
        
        # Navigation tabs frame
        nav_menu_frame = ctk.CTkFrame(self.nav_frame, fg_color="transparent")
        nav_menu_frame.grid(row=0, column=2, padx=25, sticky="e")
        
        # Navigation tab buttons definitions
        self.nav_buttons = {}
        nav_items = [
            ("Home", HomePage, "home"),
            ("Book Flight", BookingPage, "booking"),
            ("View Reservations", ReservationsPage, "reservations")
        ]
        
        for text, page_class, icon_name in nav_items:
            btn = ctk.CTkButton(
                nav_menu_frame,
                text=f"  {text}",
                font=ColorTheme.FONT_BODY_BOLD,
                text_color=ColorTheme.TEXT_SECONDARY,
                fg_color="transparent",
                hover_color=ColorTheme.BG_CARD_LIGHT,
                height=40,
                width=160,
                corner_radius=8,
                border_width=0,
                cursor="hand2",
                command=lambda p=page_class: self.show_frame(p)
            )
            btn.pack(side="left", padx=5)
            self.nav_buttons[page_class] = btn

    def show_toast(self, message, toast_type="info"):
        """Trigger a modern slide-down toast notification on the active screen"""
        ToastNotification(self, message, toast_type=toast_type)

    def update_navigation_state(self, active_page):
        """Highlight active tab button and reset secondary buttons"""
        for page_class, button in self.nav_buttons.items():
            if page_class == active_page:
                button.configure(
                    fg_color=ColorTheme.BG_CARD_LIGHT,
                    text_color=ColorTheme.ACCENT_CYAN,
                    border_width=1,
                    border_color=ColorTheme.BORDER
                )
            else:
                button.configure(
                    fg_color="transparent",
                    text_color=ColorTheme.TEXT_SECONDARY,
                    border_width=0
                )

    def show_frame(self, page_class, animate=True):
        """Switch frames using a smooth slide animation transition"""
        if page_class == self.current_page:
            return
            
        old_page = self.frames.get(self.current_page)
        new_page = self.frames[page_class]
        
        # Trigger page refresh before transitions if method is defined
        if hasattr(new_page, "refresh"):
            new_page.refresh()
            
        if not animate or old_page is None:
            # Immediate raise with no slide animation (e.g., initial startup)
            if old_page:
                old_page.place_forget()
            new_page.place(relx=0, rely=0, relwidth=1, relheight=1)
            new_page.tkraise()
            self.current_page = page_class
            self.update_navigation_state(page_class)
            return

        # Determine slide direction: left-to-right (1) or right-to-left (-1)
        pages_order = [HomePage, BookingPage, ReservationsPage, EditPage]
        try:
            old_idx = pages_order.index(self.current_page)
            new_idx = pages_order.index(page_class)
            direction = 1 if new_idx > old_idx else -1
        except ValueError:
            direction = 1
            
        # Animation loop parameters
        steps = 12
        duration_ms = 180
        delay_ms = int(duration_ms / steps)
        
        # Place new frame off-screen ready to slide in
        new_page.place(relx=direction, rely=0, relwidth=1, relheight=1)
        new_page.tkraise()
        
        def animate_step(step):
            if step > steps:
                # Rest state completion
                new_page.place(relx=0, rely=0, relwidth=1, relheight=1)
                old_page.place_forget()
                self.current_page = page_class
                self.update_navigation_state(page_class)
                return
                
            # Quadratic ease-out interpolation
            t = step / steps
            progress = t * (2 - t)
            
            old_relx = -direction * progress
            new_relx = direction * (1 - progress)
            
            old_page.place(relx=old_relx, rely=0, relwidth=1, relheight=1)
            new_page.place(relx=new_relx, rely=0, relwidth=1, relheight=1)
            
            self.after(delay_ms, lambda: animate_step(step + 1))
            
        animate_step(1)

if __name__ == "__main__":
    init_db()  # Setup database schema if first-time run
    app = App()
    app.mainloop()
