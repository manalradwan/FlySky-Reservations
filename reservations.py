import tkinter as tk
from tkinter import ttk, messagebox
from database import get_all_reservations, delete_reservation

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

class ReservationsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=ColorTheme.BACKGROUND_COLOR)
        self.controller = controller
        
        # Configure grid
        self.grid_rowconfigure(0, weight=0)
        self.grid_rowconfigure(1, weight=1)
        self.grid_rowconfigure(2, weight=0)
        self.grid_columnconfigure(0, weight=1)

        # Header frame
        header_frame = tk.Frame(self, bg=ColorTheme.PRIMARY_LIGHT, relief="solid", bd=1)
        header_frame.grid(row=0, column=0, padx=20, pady=10, sticky="ew")
        
        header = tk.Label(
            header_frame, 
            text="My Reservations", 
            font=("Arial", 18, "bold"),
            fg=ColorTheme.PRIMARY_DARK,
            bg=ColorTheme.PRIMARY_LIGHT
        )
        header.pack(pady=15)

        # Treeview frame
        tree_frame = tk.Frame(self, bg=ColorTheme.CARD_BACKGROUND, relief="solid", bd=1)
        tree_frame.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)

        # Treeview with scrollbars
        columns = ("id", "name", "flight_number", "departure", "destination", "date", "seat_number")
        
        # Create treeview
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)
        
        # Configure columns with English headers
        column_headers = {
            "id": "Booking ID",
            "name": "Passenger Name",
            "flight_number": "Flight Number", 
            "departure": "Departure City",
            "destination": "Destination City",
            "date": "Travel Date",
            "seat_number": "Seat Number"
        }
        
        for col in columns:
            self.tree.heading(col, text=column_headers[col])
            self.tree.column(col, width=120, anchor="center")
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        v_scrollbar.grid(row=0, column=1, sticky="ns", pady=5)
        h_scrollbar.grid(row=1, column=0, sticky="ew", padx=5)

        # Button frame
        button_frame = tk.Frame(self, bg=ColorTheme.BACKGROUND_COLOR)
        button_frame.grid(row=2, column=0, pady=20)
        
        self.btn_edit = tk.Button(
            button_frame,
            text="Edit Booking",
            font=("Arial", 10, "bold"),
            fg=ColorTheme.BUTTON_TEXT,
            bg=ColorTheme.BUTTON_PRIMARY,
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2",
            command=self.edit_selected
        )
        self.btn_edit.grid(row=0, column=0, padx=5)
        apply_button_hover_effects(self.btn_edit, "Primary.TButton")
        
        self.btn_delete = tk.Button(
            button_frame,
            text="Cancel Booking",
            font=("Arial", 10, "bold"),
            fg=ColorTheme.BUTTON_TEXT,
            bg=ColorTheme.BUTTON_DANGER,
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2",
            command=self.delete_selected
        )
        self.btn_delete.grid(row=0, column=1, padx=5)
        apply_button_hover_effects(self.btn_delete, "Danger.TButton")
        
        self.btn_refresh = tk.Button(
            button_frame,
            text="Refresh",
            font=("Arial", 10, "bold"),
            fg=ColorTheme.BUTTON_TEXT,
            bg=ColorTheme.BUTTON_SECONDARY,
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2",
            command=self.refresh
        )
        self.btn_refresh.grid(row=0, column=2, padx=5)
        apply_button_hover_effects(self.btn_refresh, "Secondary.TButton")
        
        self.btn_back = tk.Button(
            button_frame,
            text="Back to Home",
            font=("Arial", 10, "bold"),
            fg=ColorTheme.BUTTON_TEXT,
            bg=ColorTheme.BUTTON_SECONDARY,
            relief="flat",
            padx=15,
            pady=8,
            cursor="hand2",
            command=lambda: controller.show_frame(list(controller.frames.keys())[0])
        )
        self.btn_back.grid(row=0, column=3, padx=5)
        apply_button_hover_effects(self.btn_back, "Secondary.TButton")

        # Bind selection
        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        self.selected_id = None

        self.refresh()

    def on_select(self, event):
        sel = self.tree.selection()
        if sel:
            self.selected_id = self.tree.item(sel[0])['values'][0]
        else:
            self.selected_id = None

    def refresh(self):
        for r in self.tree.get_children():
            self.tree.delete(r)
        rows = get_all_reservations()
        for row in rows:
            self.tree.insert('', 'end', values=(row['id'], row['name'], row['flight_number'], row['departure'], row['destination'], row['date'], row['seat_number']))

    def edit_selected(self):
        if not self.selected_id:
            messagebox.showwarning("Selection Required", "Please select a booking first")
            return
        # Open edit page and pass the ID
        for cls in self.controller.frames:
            if cls.__name__ == "EditPage":
                self.controller.frames[cls].load_reservation(self.selected_id)
                self.controller.show_frame(cls)

    def delete_selected(self):
        if not self.selected_id:
            messagebox.showwarning("Selection Required", "Please select a booking first")
            return
        ok = messagebox.askyesno("Confirm Cancellation", "Are you sure you want to cancel this booking?")
        if not ok:
            return
        try:
            delete_reservation(self.selected_id)
            messagebox.showinfo("Booking Cancelled", "Your booking has been cancelled successfully")
            self.refresh()
        except Exception as e:
            messagebox.showerror("Cancellation Error", f"An error occurred while cancelling: {e}")
