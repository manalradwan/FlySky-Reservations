import tkinter as tk
import customtkinter as ctk
from datetime import datetime
from theme import ColorTheme
from database import get_all_reservations
from components import VectorIcon, AnimatedPlaneCanvas, RadarIcon

def bind_card_hover_glow(frame):
    """Bind mouse hover events to animate the card border outline with a warm gold glow"""
    frame.configure(border_color=ColorTheme.BORDER, border_width=1.5)
    
    def on_enter(event):
        frame.configure(border_color=ColorTheme.ACCENT_GOLD)
        
    def on_leave(event):
        frame.configure(border_color=ColorTheme.BORDER)
        
    def bind_all(widget):
        widget.bind("<Enter>", on_enter, add="+")
        widget.bind("<Leave>", on_leave, add="+")
        for child in widget.winfo_children():
            bind_all(child)
            
    bind_all(frame)

class HomePage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color=ColorTheme.BG_DARK)
        self.controller = controller
        
        # Configure Grid Rows with balanced spacing
        self.grid_rowconfigure(0, weight=0) # Hero animation banner
        self.grid_rowconfigure(1, weight=0) # Live Stats counter
        self.grid_rowconfigure(2, weight=1) # Interactive action tiles
        self.grid_columnconfigure(0, weight=1)
        
        # 1. Dynamic Hero Canvas Banner
        self.hero_banner = AnimatedPlaneCanvas(self, height=180, bg_color=ColorTheme.BG_DARK)
        self.hero_banner.grid(row=0, column=0, sticky="ew", padx=25, pady=(20, 15))
        
        # 2. Stats Grid Panel
        self.create_stats_panel()
        
        # 3. Action Tiles Panel
        self.create_action_panel()
        
        # Initialize stats counts
        self.refresh()

    def create_stats_panel(self):
        """Create a row showing real-time booking and flight statistics counters with generous padding"""
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.grid(row=1, column=0, sticky="ew", padx=25, pady=10)
        
        for i in range(3):
            self.stats_frame.grid_columnconfigure(i, weight=1)
            
        # Total Bookings Stat Card (Corner Radius 18px)
        self.card_total = ctk.CTkFrame(self.stats_frame, fg_color=ColorTheme.BG_CARD, corner_radius=18)
        self.card_total.grid(row=0, column=0, padx=(0, 12), sticky="ew", ipady=16)
        
        # Unique Flights Stat Card (Corner Radius 18px)
        self.card_flights = ctk.CTkFrame(self.stats_frame, fg_color=ColorTheme.BG_CARD, corner_radius=18)
        self.card_flights.grid(row=0, column=1, padx=6, sticky="ew", ipady=16)
        
        # Soonest Departure Stat Card (Corner Radius 18px)
        self.card_depart = ctk.CTkFrame(self.stats_frame, fg_color=ColorTheme.BG_CARD, corner_radius=18)
        self.card_depart.grid(row=0, column=2, padx=(12, 0), sticky="ew", ipady=16)
        
        # Fill stats cards details
        self.stat_labels = {}
        
        stat_configs = [
            (self.card_total, "TOTAL BOOKINGS", "0", ColorTheme.ACCENT_GOLD),
            (self.card_flights, "ACTIVE ROUTES", "0", ColorTheme.ACCENT_INDIGO),
            (self.card_depart, "NEXT DEPARTURE", "None Scheduled", ColorTheme.SUCCESS)
        ]
        
        for parent, title_text, init_val, color in stat_configs:
            # Subtle low-opacity border configuration
            parent.configure(border_color=ColorTheme.BORDER, border_width=1.5)
            
            lbl_title = ctk.CTkLabel(
                parent,
                text=title_text,
                font=ColorTheme.FONT_SMALL,
                text_color=ColorTheme.TEXT_SECONDARY
            )
            lbl_title.pack(pady=(14, 4))
            
            lbl_val = ctk.CTkLabel(
                parent,
                text=init_val,
                font=("Outfit", 20, "bold"),
                text_color=color
            )
            lbl_val.pack(pady=(0, 14))
            self.stat_labels[title_text] = lbl_val

    def create_action_panel(self):
        """Create action buttons and interactive vector tiles with balanced spacing"""
        action_frame = ctk.CTkFrame(self, fg_color="transparent")
        action_frame.grid(row=2, column=0, sticky="nsew", padx=25, pady=(15, 25))
        
        for i in range(3):
            action_frame.grid_columnconfigure(i, weight=1)
        action_frame.grid_rowconfigure(0, weight=1)
        
        # 1. Book Flight Action Card
        self.tile_book = ctk.CTkFrame(action_frame, fg_color=ColorTheme.BG_CARD, corner_radius=18)
        self.tile_book.grid(row=0, column=0, padx=(0, 12), sticky="nsew")
        self.build_action_card(
            self.tile_book,
            icon_type="booking",
            title="Book a Flight",
            desc="Add new passenger details, select flight destinations, dates, and assign seats.",
            btn_text="Open Booking Form",
            command=lambda: self.controller.show_frame(self.controller.frames[list(self.controller.frames.keys())[1]].__class__) # Go to booking page
        )
        
        # 2. View Reservations Action Card
        self.tile_view = ctk.CTkFrame(action_frame, fg_color=ColorTheme.BG_CARD, corner_radius=18)
        self.tile_view.grid(row=0, column=1, padx=6, sticky="nsew")
        self.build_action_card(
            self.tile_view,
            icon_type="reservations",
            title="View Reservations",
            desc="View database bookings, search names, modify details, cancel flights, and export boarding passes.",
            btn_text="Manage Bookings",
            command=lambda: self.controller.show_frame(self.controller.frames[list(self.controller.frames.keys())[2]].__class__) # Go to reservations page
        )
        
        # 3. Flight Status Radar Card
        self.tile_status = ctk.CTkFrame(action_frame, fg_color=ColorTheme.BG_CARD, corner_radius=18)
        self.tile_status.grid(row=0, column=2, padx=(12, 0), sticky="nsew")
        
        self.build_status_card(self.tile_status)
        
        # Enable glowing border highlights on hover
        bind_card_hover_glow(self.tile_book)
        bind_card_hover_glow(self.tile_view)
        bind_card_hover_glow(self.tile_status)

    def build_action_card(self, parent, icon_type, title, desc, btn_text, command):
        """Construct standard layout for Book / View cards"""
        parent.rowconfigure(0, weight=0)
        parent.rowconfigure(1, weight=1)
        parent.columnconfigure(0, weight=1)
        
        # Render clean sharp vector icon
        icon = VectorIcon(parent, icon_type, size=64, color=ColorTheme.ACCENT_GOLD, bg_color=ColorTheme.BG_CARD)
        icon.grid(row=0, column=0, pady=(25, 10))
        
        content = ctk.CTkFrame(parent, fg_color="transparent")
        content.grid(row=1, column=0, padx=25, pady=(0, 25), sticky="nsew")
        content.columnconfigure(0, weight=1)
        
        title_lbl = ctk.CTkLabel(content, text=title, font=ColorTheme.FONT_HEADER, text_color=ColorTheme.TEXT_PRIMARY)
        title_lbl.pack(pady=(0, 10))
        
        desc_lbl = ctk.CTkLabel(
            content, 
            text=desc, 
            font=ColorTheme.FONT_BODY, 
            text_color=ColorTheme.TEXT_SECONDARY,
            wraplength=260,
            justify="center"
        )
        desc_lbl.pack(fill="both", expand=True, pady=(0, 18))
        
        btn = ctk.CTkButton(
            content,
            text=btn_text,
            font=ColorTheme.FONT_BODY_BOLD,
            fg_color=ColorTheme.ACCENT_GOLD,
            hover_color="#B45309", # Subtle darker warm gold/amber hover
            text_color="#FFFFFF",
            corner_radius=10,
            height=40,
            cursor="hand2",
            command=command
        )
        btn.pack(fill="x", padx=10)

    def build_status_card(self, parent):
        """Construct specific radar status check card"""
        parent.rowconfigure(0, weight=0)
        parent.rowconfigure(1, weight=1)
        parent.columnconfigure(0, weight=1)
        
        # Render live rotating radar animation widget
        radar = RadarIcon(parent, size=70, bg_color=ColorTheme.BG_CARD)
        radar.grid(row=0, column=0, pady=(20, 10))
        
        content = ctk.CTkFrame(parent, fg_color="transparent")
        content.grid(row=1, column=0, padx=25, pady=(0, 25), sticky="nsew")
        content.columnconfigure(0, weight=1)
        
        title_lbl = ctk.CTkLabel(content, text="Flight Radar Status", font=ColorTheme.FONT_HEADER, text_color=ColorTheme.TEXT_PRIMARY)
        title_lbl.pack(pady=(0, 10))
        
        desc_lbl = ctk.CTkLabel(
            content, 
            text="Simulate air traffic networks, monitor delayed flight routes, and check altitude and timing conditions.",
            font=ColorTheme.FONT_BODY, 
            text_color=ColorTheme.TEXT_SECONDARY,
            wraplength=260,
            justify="center"
        )
        desc_lbl.pack(fill="both", expand=True, pady=(0, 18))
        
        btn = ctk.CTkButton(
            content,
            text="Launch Radar Panel",
            font=ColorTheme.FONT_BODY_BOLD,
            fg_color=ColorTheme.BG_CARD_LIGHT,
            hover_color=ColorTheme.BORDER, # Subtle transition back to border tone
            text_color=ColorTheme.ACCENT_GOLD,
            border_color=ColorTheme.BORDER,
            border_width=1.5,
            corner_radius=10,
            height=40,
            cursor="hand2",
            command=self.open_radar_simulation
        )
        btn.pack(fill="x", padx=10)

    def open_radar_simulation(self):
        """Open a themed modal dialogue presenting simulated radar sweep flight information"""
        modal = ctk.CTkToplevel(self)
        modal.title("Live Air Traffic Radar System")
        modal.geometry("460x520")
        modal.configure(fg_color=ColorTheme.BG_DARK)
        modal.resizable(False, False)
        
        # Force modal focus
        modal.transient(self.winfo_toplevel())
        modal.grab_set()
        
        # Center title
        lbl_mtitle = ctk.CTkLabel(
            modal, 
            text="FLYSKY AIR TRAFFIC MONITOR", 
            font=ColorTheme.FONT_HEADER, 
            text_color=ColorTheme.ACCENT_GOLD
        )
        lbl_mtitle.pack(pady=(25, 10))
        
        # Large interactive radar sweep
        l_radar = RadarIcon(modal, size=150, bg_color=ColorTheme.BG_DARK)
        l_radar.pack(pady=15)
        
        # Search Box label
        lbl_search = ctk.CTkLabel(
            modal, 
            text="Search Active flight number (e.g. FS102, FS506):", 
            font=ColorTheme.FONT_BODY_BOLD, 
            text_color=ColorTheme.TEXT_PRIMARY
        )
        lbl_search.pack(pady=(10, 5))
        
        # Input Frame
        in_frame = ctk.CTkFrame(modal, fg_color="transparent")
        in_frame.pack(fill="x", padx=40, pady=5)
        
        entry = ctk.CTkEntry(
            in_frame,
            placeholder_text="Enter flight code...",
            font=ColorTheme.FONT_BODY,
            fg_color=ColorTheme.BG_CARD,
            border_color=ColorTheme.BORDER,
            height=38,
            corner_radius=10
        )
        entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        # Status Label below search
        lbl_status = ctk.CTkLabel(
            modal,
            text="Radar sweeps showing active signals...",
            font=ColorTheme.FONT_BODY,
            text_color=ColorTheme.TEXT_SECONDARY
        )
        lbl_status.pack(pady=20)
        
        def lookup():
            code = entry.get().strip().upper()
            if not code:
                lbl_status.configure(text="Please enter a valid flight code.", text_color=ColorTheme.DANGER)
                return
            
            # Simulated responses
            import random
            statuses = [
                f"FLIGHT {code}: EN ROUTE (ALT 32,000 FT) - ON TIME",
                f"FLIGHT {code}: SCHEDULED - DEPARTING SOON",
                f"FLIGHT {code}: ARRIVED AT DESTINATION GATE",
                f"FLIGHT {code}: DELAYED (20 MIN) - WEATHER AT GATE",
                f"FLIGHT {code}: TAXIING - READY FOR TAKEOFF"
            ]
            lbl_status.configure(text=random.choice(statuses), text_color=ColorTheme.ACCENT_AMBER)
            
        btn_search = ctk.CTkButton(
            in_frame,
            text="Query",
            font=ColorTheme.FONT_BODY_BOLD,
            width=80,
            height=38,
            fg_color=ColorTheme.ACCENT_GOLD,
            hover_color="#B45309",
            corner_radius=10,
            cursor="hand2",
            command=lookup
        )
        btn_search.pack(side="right")
        
        btn_close = ctk.CTkButton(
            modal,
            text="Close Monitoring Monitor",
            font=ColorTheme.FONT_BODY_BOLD,
            fg_color=ColorTheme.BG_CARD_LIGHT,
            hover_color=ColorTheme.BORDER,
            text_color=ColorTheme.TEXT_PRIMARY,
            height=40,
            corner_radius=10,
            cursor="hand2",
            command=modal.destroy
        )
        btn_close.pack(fill="x", padx=40, pady=(10, 20))

    def refresh(self):
        """Query database and update counter statistics live on frame update"""
        try:
            rows = get_all_reservations()
            total_count = len(rows)
            
            # Unique active routes
            routes = set()
            for r in rows:
                if r['departure'] and r['destination']:
                    routes.add(f"{r['departure']}->{r['destination']}")
            route_count = len(routes)
            
            # Find next departure date
            next_date = "None Scheduled"
            dates = []
            for r in rows:
                if r['date']:
                    try:
                        d = datetime.strptime(r['date'], "%Y-%m-%d")
                        # Add only future or present dates
                        dates.append(d)
                    except ValueError:
                        pass
                        
            if dates:
                dates.sort()
                next_date = dates[0].strftime("%b %d, %Y")
                
            # Update counter labels
            self.stat_labels["TOTAL BOOKINGS"].configure(text=str(total_count))
            self.stat_labels["ACTIVE ROUTES"].configure(text=str(route_count))
            self.stat_labels["NEXT DEPARTURE"].configure(text=next_date)
        except Exception:
            pass
