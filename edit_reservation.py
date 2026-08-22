import tkinter as tk
import customtkinter as ctk
from database import get_reservation, update_reservation
from datetime import datetime
from theme import ColorTheme
from components import VectorIcon, ToastNotification

def validate_date(date_text):
    """Accepts YYYY-MM-DD (basic validation). Returns True if valid or empty."""
    if not date_text:
        return False
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False

class EditPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color=ColorTheme.BG_DARK)
        self.controller = controller
        self.current_id = None
        
        # Configure layout grids
        self.grid_rowconfigure(0, weight=0) # Header
        self.grid_rowconfigure(1, weight=1) # Form card
        self.grid_rowconfigure(2, weight=0) # Action buttons
        self.grid_columnconfigure(0, weight=1)
        
        # Page Title Banner
        self.header_frame = ctk.CTkFrame(
            self, 
            fg_color=ColorTheme.BG_CARD, 
            height=60, 
            corner_radius=18,
            border_color=ColorTheme.BORDER,
            border_width=1
        )
        self.header_frame.grid(row=0, column=0, padx=25, pady=(20, 10), sticky="ew")
        self.header_frame.grid_propagate(False)
        self.header_frame.columnconfigure(0, weight=1)
        self.header_frame.rowconfigure(0, weight=1)
        
        self.header_lbl = ctk.CTkLabel(
            self.header_frame, 
            text="EDIT RESERVATION DETAILS", 
            font=ColorTheme.FONT_SUBHEADER,
            text_color=ColorTheme.ACCENT_CYAN
        )
        self.header_lbl.grid(row=0, column=0)

        # Form card container
        form_frame = ctk.CTkFrame(
            self, 
            fg_color=ColorTheme.BG_CARD, 
            corner_radius=18,
            border_color=ColorTheme.BORDER,
            border_width=1
        )
        form_frame.grid(row=1, column=0, padx=25, pady=10, sticky="nsew")
        form_frame.grid_columnconfigure(0, weight=1)
        form_frame.grid_rowconfigure(0, weight=1)

        # Form content centering grid
        form_container = ctk.CTkFrame(form_frame, fg_color="transparent")
        form_container.grid(row=0, column=0, padx=50, pady=30, sticky="nsew")
        form_container.grid_columnconfigure(1, weight=1)
        form_container.grid_columnconfigure(2, weight=0) # Space for checkmark icons

        # Define input fields configs
        self.labels_txt = [
            "Full Passenger Name:", 
            "Flight Number:", 
            "Departure City:", 
            "Destination City:", 
            "Travel Date (YYYY-MM-DD):", 
            "Seat Assignment:"
        ]
        
        self.vars = [tk.StringVar() for _ in self.labels_txt]
        self.entries = []
        self.indicators = [] # Validation checkmark widgets

        for i, text in enumerate(self.labels_txt):
            form_container.grid_rowconfigure(i, weight=1)
            
            # Label
            lbl = ctk.CTkLabel(
                form_container, 
                text=text, 
                font=ColorTheme.FONT_BODY_BOLD,
                text_color=ColorTheme.TEXT_SECONDARY,
                anchor="e"
            )
            lbl.grid(row=i, column=0, sticky="e", padx=(0, 18), pady=10)
            
            # Entry box
            entry = ctk.CTkEntry(
                form_container,
                textvariable=self.vars[i],
                font=ColorTheme.FONT_BODY,
                fg_color=ColorTheme.BG_DARK,
                border_color=ColorTheme.BORDER,
                text_color=ColorTheme.TEXT_PRIMARY,
                height=38,
                corner_radius=10
            )
            entry.grid(row=i, column=1, sticky="ew", pady=10)
            self.entries.append(entry)
            
            # Validation status indicator frame
            ind_frame = ctk.CTkFrame(form_container, width=32, height=32, fg_color="transparent")
            ind_frame.grid(row=i, column=2, padx=(10, 0), pady=10)
            ind_frame.pack_propagate(False)
            self.indicators.append(ind_frame)

            # Bind key release to real-time inputs formatter & validator
            if i == 4: # Date field
                entry.bind("<KeyRelease>", lambda e, idx=i: self.handle_date_entry(e, idx))
            else:
                entry.bind("<KeyRelease>", lambda e, idx=i: self.validate_text_field(e, idx))

        # Bottom Page Buttons bar
        button_frame = ctk.CTkFrame(self, fg_color="transparent")
        button_frame.grid(row=2, column=0, padx=25, pady=(10, 25), sticky="ew")
        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)
        
        # Confirm Submit Button
        self.btn_submit = ctk.CTkButton(
            button_frame,
            text="Update Booking Details",
            font=ColorTheme.FONT_BODY_BOLD,
            fg_color=ColorTheme.SUCCESS,
            hover_color="#059669", # darker green
            text_color="#FFFFFF",
            corner_radius=12,
            height=45,
            cursor="hand2",
            command=self.update_res
        )
        self.btn_submit.grid(row=0, column=0, padx=(0, 10), sticky="ew")

        # Back to reservations list button
        self.btn_back = ctk.CTkButton(
            button_frame,
            text="Cancel and Return",
            font=ColorTheme.FONT_BODY_BOLD,
            fg_color=ColorTheme.BG_CARD,
            hover_color=ColorTheme.BG_CARD_LIGHT,
            text_color=ColorTheme.TEXT_PRIMARY,
            border_color=ColorTheme.BORDER,
            border_width=1.5,
            corner_radius=12,
            height=45,
            cursor="hand2",
            command=self.return_to_reservations
        )
        self.btn_back.grid(row=0, column=1, padx=(10, 0), sticky="ew")

    def load_reservation(self, res_id):
        """Fetch booking details from SQLite database and populate fields"""
        row = get_reservation(res_id)
        if not row:
            self.controller.show_toast("Failed to locate booking record!", "error")
            return
            
        self.current_id = res_id
        
        # Set values
        self.vars[0].set(row['name'])
        self.vars[1].set(row['flight_number'])
        self.vars[2].set(row['departure'])
        self.vars[3].set(row['destination'])
        self.vars[4].set(row['date'])
        self.vars[5].set(row['seat_number'])
        
        # Refresh header label
        self.header_lbl.configure(text=f"EDIT RESERVATION #{res_id}")
        
        # Trigger validation checkmarks for all fields upon loading
        for i in range(len(self.vars)):
            val = self.vars[i].get().strip()
            if i == 4:
                self.set_field_indicator(i, validate_date(val))
            else:
                self.set_field_indicator(i, len(val) > 0)

    def validate_text_field(self, event, idx):
        """Validate non-empty strings in real-time and draw green/red indicators"""
        val = self.vars[idx].get().strip()
        self.set_field_indicator(idx, len(val) > 0)

    def handle_date_entry(self, event, idx):
        """Perform auto-masking inputs on dates (YYYY-MM-DD) and validate formatting"""
        if event.keysym in ("Backspace", "Delete", "Left", "Right", "Shift_L", "Shift_R", "Control_L", "Control_R"):
            val = self.vars[idx].get().strip()
            self.set_field_indicator(idx, validate_date(val))
            return
            
        entry = event.widget
        val = entry.get()
        
        # Extract digits
        digits = "".join([c for c in val if c.isdigit()])[:8]
        
        # Apply formatting mask
        formatted = ""
        if len(digits) > 0:
            formatted += digits[:4]
        if len(digits) > 4:
            formatted += "-" + digits[4:6]
        if len(digits) > 6:
            formatted += "-" + digits[6:8]
            
        if val != formatted:
            entry.delete(0, "end")
            entry.insert(0, formatted)
            
        self.set_field_indicator(idx, validate_date(formatted))

    def set_field_indicator(self, idx, is_valid):
        """Update inline indicators checkmarks and paint focus border highlights"""
        # Clear previous indicator drawings
        for child in self.indicators[idx].winfo_children():
            child.destroy()
            
        entry = self.entries[idx]
        val = self.vars[idx].get().strip()
        
        if not val:
            entry.configure(border_color=ColorTheme.BORDER)
            return
            
        if is_valid:
            entry.configure(border_color=ColorTheme.SUCCESS)
            icon = VectorIcon(self.indicators[idx], "checkmark", size=24, bg_color=ColorTheme.BG_CARD)
            icon.pack()
        else:
            entry.configure(border_color=ColorTheme.DANGER)
            icon = VectorIcon(self.indicators[idx], "crossmark", size=24, bg_color=ColorTheme.BG_CARD)
            icon.pack()

    def update_res(self):
        """Commit modified changes to database and raise confirmations"""
        if not self.current_id:
            self.controller.show_toast("No active reservation loaded to edit!", "error")
            return
            
        name = self.vars[0].get().strip()
        flight_no = self.vars[1].get().strip()
        departure = self.vars[2].get().strip()
        destination = self.vars[3].get().strip()
        date = self.vars[4].get().strip()
        seat = self.vars[5].get().strip()

        # Submit validation checks
        if not name:
            self.controller.show_toast("Passenger name cannot be empty!", "error")
            return
        if not flight_no:
            self.controller.show_toast("Flight number cannot be empty!", "error")
            return
        if not departure:
            self.controller.show_toast("Departure city cannot be empty!", "error")
            return
        if not destination:
            self.controller.show_toast("Destination city cannot be empty!", "error")
            return
        if not validate_date(date):
            self.controller.show_toast("Please enter a valid Travel Date (YYYY-MM-DD)!", "error")
            return
        if not seat:
            self.controller.show_toast("Seat assignment cannot be empty!", "error")
            return

        try:
            update_reservation(self.current_id, name, flight_no, departure, destination, date, seat)
            self.controller.show_toast("Reservation Updated Successfully!", "success")
            
            # Refresh Reservations page list & stats on homepage
            for cls in self.controller.frames:
                if cls.__name__ == "ReservationsPage":
                    self.controller.frames[cls].refresh()
                elif cls.__name__ == "HomePage":
                    self.controller.frames[cls].refresh()
                    
            # Return to Reservations tab
            self.return_to_reservations()
        except Exception as e:
            self.controller.show_toast(f"Database update failed: {e}", "error")

    def return_to_reservations(self):
        """Navigate back to the reservations list"""
        # Reservations tab index is 2
        for cls in self.controller.frames:
            if cls.__name__ == "ReservationsPage":
                self.controller.show_frame(cls)
                break

    def refresh(self):
        pass
