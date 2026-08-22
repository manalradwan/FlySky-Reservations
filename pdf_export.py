import os
import random
from reportlab.pdfgen import canvas
from reportlab.lib import colors

def generate_pdf_ticket(reservation, filename):
    """Generate a highly professional boarding pass ticket in PDF format matching the gold/charcoal theme"""
    # A single ticket size is nice: 600 x 240 points
    c = canvas.Canvas(filename, pagesize=(600, 240))
    
    # Background slate-charcoal fill for the outer canvas area
    c.setFillColor(colors.HexColor("#13171F"))
    c.rect(0, 0, 600, 240, fill=True, stroke=False)
    
    # Boarding Pass Main Card Background (soft elevated surface)
    c.setFillColor(colors.HexColor("#1C222D"))
    c.setStrokeColor(colors.HexColor("#2D3748"))
    c.setLineWidth(1.5)
    
    # Draw rounded rectangle for boarding pass card container
    path = c.beginPath()
    x, y, w, h, r = 20, 20, 560, 200, 10
    path.roundRect(x, y, w, h, r)
    c.drawPath(path, fill=True, stroke=True)
    
    # Top banner bar (Warm Gold)
    c.setFillColor(colors.HexColor("#D97706"))
    c.rect(20, 175, 560, 45, fill=True, stroke=False)
    
    # Re-draw outline card boundary to mask rectangular edges of the banner
    c.setStrokeColor(colors.HexColor("#2D3748"))
    c.drawPath(path, fill=False, stroke=True)
    
    # Header Text
    c.setFillColor(colors.white)
    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, 193, "FLYSKY AIRLINES")
    c.setFont("Helvetica", 10)
    c.drawString(165, 193, "|  BOARDING PASS & FLIGHT CONFIRMATION")
    
    c.setFont("Helvetica-Bold", 10)
    c.drawRightString(550, 193, f"CONFIRMATION ID: #{reservation['id']}")
    
    # Grid column labels (Slate Gray Text)
    c.setFillColor(colors.HexColor("#94A3B8"))
    c.setFont("Helvetica-Bold", 8)
    
    c.drawString(40, 140, "PASSENGER NAME")
    c.drawString(40, 95, "DEPARTURE CITY")
    c.drawString(190, 95, "DESTINATION CITY")
    
    c.drawString(345, 140, "FLIGHT NO")
    c.drawString(345, 95, "TRAVEL DATE")
    c.drawString(440, 140, "SEAT")
    
    # Grid content values (Off-white / Cream Text)
    c.setFillColor(colors.HexColor("#F1F5F9"))
    c.setFont("Helvetica-Bold", 12)
    
    name_str = str(reservation['name']).upper()
    if len(name_str) > 28:
        name_str = name_str[:25] + "..."
    c.drawString(40, 120, name_str)
    
    c.drawString(40, 75, str(reservation['departure']).upper() or "N/A")
    c.drawString(190, 75, str(reservation['destination']).upper() or "N/A")
    
    c.drawString(345, 120, str(reservation['flight_number']).upper() or "N/A")
    c.drawString(345, 75, str(reservation['date']) or "N/A")
    
    # Highlight Seat in Amber Gold
    c.setFillColor(colors.HexColor("#EAB308"))
    c.setFont("Helvetica-Bold", 14)
    c.drawString(440, 120, str(reservation['seat_number']).upper() or "N/A")
    
    # Draw a dotted vertical separator divider for the stub
    c.setStrokeColor(colors.HexColor("#2D3748"))
    c.setLineWidth(1)
    # Draw dashed line
    c.line(490, 20, 490, 175)
    
    # Stub content (Right side)
    c.setFillColor(colors.HexColor("#94A3B8"))
    c.setFont("Helvetica-Bold", 7)
    c.drawString(502, 145, "PASSENGER")
    c.setFillColor(colors.HexColor("#F1F5F9"))
    c.setFont("Helvetica-Bold", 8)
    name_stub = str(reservation['name']).upper()
    if len(name_stub) > 13:
        name_stub = name_stub[:11] + ".."
    c.drawString(502, 132, name_stub)
    
    c.setFillColor(colors.HexColor("#94A3B8"))
    c.setFont("Helvetica-Bold", 7)
    c.drawString(502, 105, "FLIGHT")
    c.setFillColor(colors.HexColor("#F1F5F9"))
    c.setFont("Helvetica-Bold", 8)
    c.drawString(502, 92, str(reservation['flight_number']).upper() or "N/A")
    
    c.setFillColor(colors.HexColor("#94A3B8"))
    c.setFont("Helvetica-Bold", 7)
    c.drawString(502, 65, "SEAT")
    c.setFillColor(colors.HexColor("#EAB308"))
    c.setFont("Helvetica-Bold", 10)
    c.drawString(502, 52, str(reservation['seat_number']).upper() or "N/A")
    
    # Draw Barcode on the stub bottom
    c.setFillColor(colors.HexColor("#F1F5F9"))
    barcode_x = 502
    barcode_y = 26
    barcode_h = 16
    
    # Seed consistent barcode pattern based on reservation ID
    random.seed(reservation['id'])
    for i in range(12):
        w_bar = random.choice([1, 2, 3])
        c.rect(barcode_x, barcode_y, w_bar, barcode_h, fill=True, stroke=False)
        barcode_x += w_bar + random.choice([1, 2])
        
    c.showPage()
    c.save()
