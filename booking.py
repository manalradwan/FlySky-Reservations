import tkinter as tk
from tkinter import ttk, messagebox
from database import create_reservation
from datetime import datetime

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

def validate_date(date_text):
    """Accepts YYYY-MM-DD (basic validation). Returns True if valid or empty."""
    if not date_text:
        return True
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


class BookingPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=ColorTheme.BACKGROUND_COLOR)
        self.controller = controller
        
        # Configure grid
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=3)
        self.grid_rowconfigure(2, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Header frame
        header_frame = tk.Frame(self, bg=ColorTheme.PRIMARY_LIGHT, relief="solid", bd=1)
        header_frame.grid(row=0, column=0, padx=20, pady=10, sticky="ew")
        
        header = tk.Label(
            header_frame, 
            text="Book Your Flight", 
            font=("Arial", 18, "bold"),
            fg=ColorTheme.PRIMARY_DARK,
            bg=ColorTheme.PRIMARY_LIGHT
        )
        header.pack(pady=15)

        # Form frame
        form_frame = tk.Frame(self, bg=ColorTheme.CARD_BACKGROUND, relief="solid", bd=1)
        form_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        form_frame.grid_rowconfigure(0, weight=1)
        form_frame.grid_columnconfigure(0, weight=1)
        form_frame.grid_columnconfigure(1, weight=2)

        # Form container for centering
        form_container = tk.Frame(form_frame, bg=ColorTheme.CARD_BACKGROUND)
        form_container.grid(row=0, column=0, columnspan=2, padx=40, pady=30, sticky="nsew")
        form_container.grid_columnconfigure(1, weight=1)

        # Form fields
        labels = ["Full Name:", "Flight Number:", "Departure City:", "Destination City:", "Travel Date (YYYY-MM-DD):", "Seat Number:"]
        self.vars = [tk.StringVar() for _ in labels]

        for i, txt in enumerate(labels):
            # Label
            label = tk.Label(
                form_container, 
                text=txt, 
                font=("Arial", 11, "bold"),
                fg=ColorTheme.TEXT_PRIMARY,
                bg=ColorTheme.CARD_BACKGROUND,
                anchor="e"
            )
            label.grid(row=i, column=0, sticky="e", padx=(0, 15), pady=8)
            
            # Entry
            entry = tk.Entry(
                form_container, 
                textvariable=self.vars[i],
                font=("Arial", 11),
                bg=ColorTheme.CARD_BACKGROUND,
                fg=ColorTheme.TEXT_PRIMARY,
                relief="solid",
                bd=1,
                insertbackground=ColorTheme.TEXT_PRIMARY
            )
            entry.grid(row=i, column=1, sticky="ew", pady=8, ipady=8)

        # Button frame
        button_frame = tk.Frame(self, bg=ColorTheme.BACKGROUND_COLOR)
        button_frame.grid(row=2, column=0, pady=20)
        
        btn_submit = tk.Button(
            button_frame,
            text="Confirm Booking",
            font=("Arial", 12, "bold"),
            fg=ColorTheme.BUTTON_TEXT,
            bg=ColorTheme.BUTTON_SUCCESS,
            relief="flat",
            padx=25,
            pady=12,
            cursor="hand2",
            command=self.submit
        )
        btn_submit.grid(row=0, column=0, padx=10)
        apply_button_hover_effects(btn_submit, "Success.TButton")

        btn_back = tk.Button(
            button_frame,
            text="Back to Home",
            font=("Arial", 12, "bold"),
            fg=ColorTheme.BUTTON_TEXT,
            bg=ColorTheme.BUTTON_SECONDARY,
            relief="flat",
            padx=25,
            pady=12,
            cursor="hand2",
            command=lambda: controller.show_frame(list(controller.frames.keys())[0])
        )
        btn_back.grid(row=0, column=1, padx=10)
        apply_button_hover_effects(btn_back, "Secondary.TButton")

    def submit(self):
        name = self.vars[0].get().strip()
        flight_no = self.vars[1].get().strip()
        departure = self.vars[2].get().strip()
        destination = self.vars[3].get().strip()
        date = self.vars[4].get().strip()
        seat = self.vars[5].get().strip()

        if not name:
            messagebox.showwarning("Validation Error", "Full name cannot be empty")
            return
        if not validate_date(date):
            messagebox.showwarning("Validation Error", "Please enter date in YYYY-MM-DD format or leave empty")
            return

        try:
            new_id = create_reservation(name, flight_no, departure, destination, date, seat)
            messagebox.showinfo("Booking Confirmed", f"Your flight has been booked successfully! Booking ID: {new_id}")
            for v in self.vars:
                v.set("")
            # Refresh reservations page if it exists
            for cls in self.controller.frames:
                if cls.__name__ == "ReservationsPage":
                    self.controller.frames[cls].refresh()
        except Exception as e:
            messagebox.showerror("Booking Error", f"An error occurred while booking: {e}")
