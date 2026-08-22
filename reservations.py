import tkinter as tk
from tkinter import ttk
import customtkinter as ctk
from database import get_all_reservations, delete_reservation, get_reservation
from theme import ColorTheme
from components import VectorIcon, ToastNotification
from pdf_export import generate_pdf_ticket

class ReservationsPage(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent, fg_color=ColorTheme.BG_DARK)
        self.controller = controller
        
        # Configure Grid Rows
        self.grid_rowconfigure(0, weight=0) # Header banner
        self.grid_rowconfigure(1, weight=0) # Search bar frame
        self.grid_rowconfigure(2, weight=1) # Treeview data table
        self.grid_rowconfigure(3, weight=0) # Action buttons panel
        self.grid_columnconfigure(0, weight=1)

        # 1. Page Title Header
        header_frame = ctk.CTkFrame(
            self, 
            fg_color=ColorTheme.BG_CARD, 
            height=60, 
            corner_radius=18,
            border_color=ColorTheme.BORDER,
            border_width=1
        )
        header_frame.grid(row=0, column=0, padx=25, pady=(20, 10), sticky="ew")
        header_frame.grid_propagate(False)
        header_frame.columnconfigure(0, weight=1)
        header_frame.rowconfigure(0, weight=1)
        
        header = ctk.CTkLabel(
            header_frame, 
            text="MANAGE PASSENGER RESERVATIONS", 
            font=ColorTheme.FONT_SUBHEADER,
            text_color=ColorTheme.ACCENT_CYAN
        )
        header.grid(row=0, column=0)

        # 2. Interactive Search and Filter Bar
        search_frame = ctk.CTkFrame(self, fg_color="transparent")
        search_frame.grid(row=1, column=0, padx=25, pady=5, sticky="ew")
        search_frame.columnconfigure(1, weight=1)
        
        # Search Icon vector graphic
        self.search_icon = VectorIcon(search_frame, "search", size=24, color=ColorTheme.TEXT_SECONDARY, bg_color=ColorTheme.BG_DARK)
        self.search_icon.grid(row=0, column=0, padx=(5, 10))
        
        # Search query string variable
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *args: self.filter_reservations())
        
        self.search_entry = ctk.CTkEntry(
            search_frame,
            textvariable=self.search_var,
            placeholder_text="Filter passengers, flight numbers, departures, destinations...",
            font=ColorTheme.FONT_BODY,
            fg_color=ColorTheme.BG_CARD,
            border_color=ColorTheme.BORDER,
            text_color=ColorTheme.TEXT_PRIMARY,
            height=38,
            corner_radius=10
        )
        self.search_entry.grid(row=0, column=1, sticky="ew")

        # 3. Data Treeview Frame Container
        tree_container = ctk.CTkFrame(
            self, 
            fg_color=ColorTheme.BG_CARD, 
            corner_radius=18,
            border_color=ColorTheme.BORDER,
            border_width=1
        )
        tree_container.grid(row=2, column=0, padx=25, pady=10, sticky="nsew")
        tree_container.grid_rowconfigure(0, weight=1)
        tree_container.grid_columnconfigure(0, weight=1)

        # Table Column Keys
        columns = ("id", "name", "flight_number", "departure", "destination", "date", "seat_number")
        
        # Standard TTK Treeview (Styled centrally in main.py)
        self.tree = ttk.Treeview(tree_container, columns=columns, show="headings", height=15)
        
        # Configure header columns
        column_headers = {
            "id": "Booking ID",
            "name": "Passenger Name",
            "flight_number": "Flight Code", 
            "departure": "Departure City",
            "destination": "Destination City",
            "date": "Travel Date",
            "seat_number": "Seat"
        }
        
        # Adjust width percentages
        col_widths = {
            "id": 85,
            "name": 190,
            "flight_number": 105,
            "departure": 140,
            "destination": 140,
            "date": 120,
            "seat_number": 80
        }
        
        for col in columns:
            self.tree.heading(col, text=column_headers[col])
            self.tree.column(col, width=col_widths[col], anchor="center")
            
        # Themed dark Scrollbar elements
        v_scrollbar = ttk.Scrollbar(tree_container, orient="vertical", command=self.tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_container, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid positioning inside container
        self.tree.grid(row=0, column=0, sticky="nsew", padx=(15, 0), pady=(15, 0))
        v_scrollbar.grid(row=0, column=1, sticky="ns", padx=(0, 15), pady=(15, 0))
        h_scrollbar.grid(row=1, column=0, sticky="ew", padx=(15, 0), pady=(0, 15))

        # Assign alternate rows striping colors
        self.tree.tag_configure("evenrow", background=ColorTheme.BG_CARD)
        self.tree.tag_configure("oddrow", background=ColorTheme.ALT_ROW_BG)

        # 4. Action Buttons Bar
        self.create_buttons_panel()
        
        # Selection handlers
        self.tree.bind("<<TreeviewSelect>>", self.on_select)
        self.selected_id = None

        # Fetch initial bookings data list
        self.refresh()

    def create_buttons_panel(self):
        """Construct the buttons action grid below the tree table"""
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.grid(row=3, column=0, padx=25, pady=(10, 25), sticky="ew")
        
        for i in range(5):
            btn_frame.grid_columnconfigure(i, weight=1)
            
        # Edit Booking Button
        self.btn_edit = ctk.CTkButton(
            btn_frame,
            text="  Edit Details",
            font=ColorTheme.FONT_BODY_BOLD,
            fg_color=ColorTheme.BG_CARD_LIGHT,
            hover_color=ColorTheme.BORDER,
            text_color=ColorTheme.ACCENT_CYAN,
            border_color=ColorTheme.BORDER,
            border_width=1.5,
            corner_radius=12,
            height=40,
            cursor="hand2",
            command=self.edit_selected
        )
        self.btn_edit.grid(row=0, column=0, padx=(0, 5), sticky="ew")
        
        # Export PDF Ticket Button
        self.btn_pdf = ctk.CTkButton(
            btn_frame,
            text="  Export Boarding Pass",
            font=ColorTheme.FONT_BODY_BOLD,
            fg_color=ColorTheme.ACCENT_CYAN,
            hover_color=ColorTheme.ACCENT_SKY,
            text_color="#FFFFFF",
            corner_radius=12,
            height=40,
            cursor="hand2",
            command=self.export_pdf_ticket
        )
        self.btn_pdf.grid(row=0, column=1, padx=5, sticky="ew")

        # Cancel Booking Button
        self.btn_delete = ctk.CTkButton(
            btn_frame,
            text="  Cancel Reservation",
            font=ColorTheme.FONT_BODY_BOLD,
            fg_color=ColorTheme.DANGER,
            hover_color="#DC2626", # darker red
            text_color="#FFFFFF",
            corner_radius=12,
            height=40,
            cursor="hand2",
            command=self.delete_selected
        )
        self.btn_delete.grid(row=0, column=2, padx=5, sticky="ew")

        # Refresh Data Table Button
        self.btn_refresh = ctk.CTkButton(
            btn_frame,
            text="  Refresh Data",
            font=ColorTheme.FONT_BODY_BOLD,
            fg_color=ColorTheme.BG_CARD_LIGHT,
            hover_color=ColorTheme.BORDER,
            text_color=ColorTheme.TEXT_PRIMARY,
            border_color=ColorTheme.BORDER,
            border_width=1.5,
            corner_radius=12,
            height=40,
            cursor="hand2",
            command=self.refresh
        )
        self.btn_refresh.grid(row=0, column=3, padx=5, sticky="ew")

        # Back to Dashboard
        self.btn_back = ctk.CTkButton(
            btn_frame,
            text="  Back to Home",
            font=ColorTheme.FONT_BODY_BOLD,
            fg_color=ColorTheme.BG_CARD,
            hover_color=ColorTheme.BG_CARD_LIGHT,
            text_color=ColorTheme.TEXT_SECONDARY,
            border_color=ColorTheme.BORDER,
            border_width=1.5,
            corner_radius=12,
            height=40,
            cursor="hand2",
            command=lambda: self.controller.show_frame(list(self.controller.frames.keys())[0])
        )
        self.btn_back.grid(row=0, column=4, padx=(5, 0), sticky="ew")

    def on_select(self, event):
        """Store internal selected booking ID on row highlighted"""
        sel = self.tree.selection()
        if sel:
            self.selected_id = self.tree.item(sel[0])['values'][0]
        else:
            self.selected_id = None

    def refresh(self):
        """Fetch reservations list from SQLite database and populate table with styling tags"""
        self.search_entry.delete(0, "end") # Reset search text during refresh
        self.populate_tree(get_all_reservations())

    def populate_tree(self, rows):
        """Insert records into ttk.Treeview utilizing alternate tags striping"""
        for r in self.tree.get_children():
            self.tree.delete(r)
            
        for idx, row in enumerate(rows):
            tag = "evenrow" if idx % 2 == 0 else "oddrow"
            self.tree.insert(
                '', 
                'end', 
                values=(
                    row['id'], 
                    row['name'], 
                    row['flight_number'], 
                    row['departure'], 
                    row['destination'], 
                    row['date'], 
                    row['seat_number']
                ), 
                tags=(tag,)
            )

    def filter_reservations(self):
        """Interactively filter active tree lines on query entry keyboard releases"""
        query = self.search_var.get().strip().lower()
        if not query:
            # Fallback refresh
            self.populate_tree(get_all_reservations())
            return
            
        all_rows = get_all_reservations()
        filtered = []
        for r in all_rows:
            match = (
                query in str(r['id']).lower() or
                query in str(r['name']).lower() or
                query in str(r['flight_number']).lower() or
                query in str(r['departure']).lower() or
                query in str(r['destination']).lower() or
                query in str(r['date']).lower() or
                query in str(r['seat_number']).lower()
            )
            if match:
                filtered.append(r)
        self.populate_tree(filtered)

    def edit_selected(self):
        """Pass the highlighted row reservation details into EditPage controller"""
        if not self.selected_id:
            self.controller.show_toast("Please select a booking to edit!", "warning")
            return
            
        for cls in self.controller.frames:
            if cls.__name__ == "EditPage":
                self.controller.frames[cls].load_reservation(self.selected_id)
                self.controller.show_frame(cls)

    def export_pdf_ticket(self):
        """Export professional boarding pass ticket in PDF format using reportlab"""
        if not self.selected_id:
            self.controller.show_toast("Please select a booking to export PDF!", "warning")
            return
            
        try:
            res = get_reservation(self.selected_id)
            if not res:
                self.controller.show_toast("Booking record not found in database!", "error")
                return
                
            pdf_filename = f"BoardingPass_ID_{self.selected_id}.pdf"
            generate_pdf_ticket(res, pdf_filename)
            self.controller.show_toast(f"Boarding Pass Exported: {pdf_filename}", "success")
        except Exception as e:
            self.controller.show_toast(f"PDF Export failed: {e}", "error")

    def delete_selected(self):
        """Delete highlighted reservation with a confirmation toast notification"""
        if not self.selected_id:
            self.controller.show_toast("Please select a booking to cancel!", "warning")
            return
            
        # Draw custom themed confirmation dialog or standard confirm popup
        from tkinter import messagebox
        ok = messagebox.askyesno(
            "Confirm Cancellation", 
            f"Are you sure you want to cancel booking #{self.selected_id}?\nThis action cannot be undone."
        )
        if not ok:
            return
            
        try:
            delete_reservation(self.selected_id)
            self.controller.show_toast(f"Booking #{self.selected_id} cancelled successfully.", "success")
            self.refresh()
            
            # Request homepage stat counter updates
            for cls in self.controller.frames:
                if cls.__name__ == "HomePage":
                    self.controller.frames[cls].refresh()
        except Exception as e:
            self.controller.show_toast(f"Cancellation failed: {e}", "error")
