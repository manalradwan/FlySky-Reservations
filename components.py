import tkinter as tk
import customtkinter as ctk
import math
from theme import ColorTheme

def blend_hex_colors(color1, color2, weight):
    """Blend two hex colors with a weight from 0.0 to 1.0"""
    try:
        r1, g1, b1 = int(color1[1:3], 16), int(color1[3:5], 16), int(color1[5:7], 16)
        r2, g2, b2 = int(color2[1:3], 16), int(color2[3:5], 16), int(color2[5:7], 16)
        r = min(255, max(0, int(r1 * weight + r2 * (1 - weight))))
        g = min(255, max(0, int(g1 * weight + g2 * (1 - weight))))
        b = min(255, max(0, int(b1 * weight + b2 * (1 - weight))))
        return f"#{r:02x}{g:02x}{b:02x}"
    except Exception:
        return color2

class VectorIcon(ctk.CTkCanvas):
    """Canvas-based sharp geometric vector rendering class for custom icons"""
    def __init__(self, parent, icon_type, size=32, color=ColorTheme.ACCENT_CYAN, bg_color=ColorTheme.BG_CARD, **kwargs):
        super().__init__(parent, width=size, height=size, bg=bg_color, highlightthickness=0, **kwargs)
        self.size = size
        self.color = color
        self.icon_type = icon_type
        self.draw_icon()

    def draw_icon(self):
        self.delete("all")
        s = self.size
        c = self.color
        
        if self.icon_type == "airplane":
            # Stylized jet plane silhouette scaled to size s
            pts = [
                (0.50 * s, 0.10 * s), # Nose
                (0.56 * s, 0.35 * s), # Wing root top right
                (0.90 * s, 0.60 * s), # Wing tip right
                (0.85 * s, 0.67 * s), # Wing trailing edge right
                (0.56 * s, 0.55 * s), # Fuselage right
                (0.55 * s, 0.80 * s), # Tail root right
                (0.72 * s, 0.90 * s), # Tail tip right
                (0.68 * s, 0.95 * s), # Tail trailing edge right
                (0.50 * s, 0.88 * s), # Fuselage back
                (0.32 * s, 0.95 * s), # Tail trailing edge left
                (0.28 * s, 0.90 * s), # Tail tip left
                (0.45 * s, 0.80 * s), # Tail root left
                (0.44 * s, 0.55 * s), # Fuselage left
                (0.15 * s, 0.67 * s), # Wing trailing edge left
                (0.10 * s, 0.60 * s), # Wing tip left
                (0.44 * s, 0.35 * s), # Wing root top left
            ]
            self.create_polygon(pts, fill=c, outline="", smooth=True)
            
        elif self.icon_type == "reservations":
            # Clipboard checklist icon
            # Board
            self.create_round_rect(0.15 * s, 0.20 * s, 0.85 * s, 0.90 * s, radius=4, fill="", outline=c, width=2)
            # Clip
            self.create_round_rect(0.35 * s, 0.10 * s, 0.65 * s, 0.25 * s, radius=2, fill=c, outline="", width=1)
            # Check lines
            self.create_line(0.35 * s, 0.40 * s, 0.75 * s, 0.40 * s, fill=c, width=2)
            self.create_line(0.35 * s, 0.55 * s, 0.75 * s, 0.55 * s, fill=c, width=2)
            self.create_line(0.35 * s, 0.70 * s, 0.60 * s, 0.70 * s, fill=c, width=2)
            # Checked checkmark dots/boxes
            self.create_oval(0.23 * s, 0.36 * s, 0.29 * s, 0.44 * s, fill=ColorTheme.SUCCESS, outline="")
            self.create_oval(0.23 * s, 0.51 * s, 0.29 * s, 0.59 * s, fill=ColorTheme.SUCCESS, outline="")
            self.create_oval(0.23 * s, 0.66 * s, 0.29 * s, 0.74 * s, fill=c, outline="")
            
        elif self.icon_type == "booking":
            # Ticket icon
            # Ticket outline
            self.create_round_rect(0.10 * s, 0.25 * s, 0.90 * s, 0.75 * s, radius=5, fill="", outline=c, width=2)
            # Dash separator
            self.create_line(0.70 * s, 0.25 * s, 0.70 * s, 0.75 * s, fill=c, width=1, dash=(3, 3))
            # Ticket circles cuts
            self.create_oval(0.05 * s, 0.45 * s, 0.15 * s, 0.55 * s, fill=self["bg"], outline="")
            self.create_oval(0.85 * s, 0.45 * s, 0.95 * s, 0.55 * s, fill=self["bg"], outline="")
            # Airplane silhouette inside ticket
            self.create_line(0.25 * s, 0.50 * s, 0.55 * s, 0.50 * s, fill=c, width=3)
            self.create_line(0.40 * s, 0.35 * s, 0.45 * s, 0.65 * s, fill=c, width=2)
            
        elif self.icon_type == "status":
            # Globe with plane circle
            self.create_oval(0.10 * s, 0.10 * s, 0.90 * s, 0.90 * s, outline=c, width=2)
            self.create_oval(0.25 * s, 0.10 * s, 0.75 * s, 0.90 * s, outline=c, width=1)
            self.create_line(0.10 * s, 0.50 * s, 0.90 * s, 0.50 * s, fill=c, width=1)
            # Small diagonal airplane
            pts = [
                (0.70 * s, 0.30 * s),
                (0.80 * s, 0.25 * s),
                (0.90 * s, 0.40 * s),
                (0.75 * s, 0.45 * s),
            ]
            self.create_polygon(pts, fill=ColorTheme.ACCENT_SKY)
            
        elif self.icon_type == "checkmark":
            # Green checkmark for validation
            self.create_oval(0.15 * s, 0.15 * s, 0.85 * s, 0.85 * s, fill=ColorTheme.SUCCESS, outline="")
            self.create_line(0.35 * s, 0.50 * s, 0.48 * s, 0.62 * s, fill="#FFFFFF", width=3)
            self.create_line(0.48 * s, 0.62 * s, 0.68 * s, 0.38 * s, fill="#FFFFFF", width=3)
            
        elif self.icon_type == "crossmark":
            # Red crossmark for errors
            self.create_oval(0.15 * s, 0.15 * s, 0.85 * s, 0.85 * s, fill=ColorTheme.DANGER, outline="")
            self.create_line(0.35 * s, 0.35 * s, 0.65 * s, 0.65 * s, fill="#FFFFFF", width=3)
            self.create_line(0.65 * s, 0.35 * s, 0.35 * s, 0.65 * s, fill="#FFFFFF", width=3)
            
        elif self.icon_type == "pdf":
            # Document outline
            self.create_round_rect(0.20 * s, 0.15 * s, 0.80 * s, 0.85 * s, radius=3, fill="", outline=c, width=2)
            # Folded page corner
            self.create_polygon(0.60 * s, 0.15 * s, 0.80 * s, 0.15 * s, 0.80 * s, 0.35 * s, 0.60 * s, 0.35 * s, fill=c)
            # Text inside
            self.create_text(0.50 * s, 0.55 * s, text="PDF", fill=c, font=("Arial", int(s * 0.22), "bold"))
            
        elif self.icon_type == "edit":
            # Pencil writing on page
            self.create_round_rect(0.15 * s, 0.25 * s, 0.70 * s, 0.85 * s, radius=2, fill="", outline=c, width=2)
            # Pencil diagonal shape
            self.create_line(0.40 * s, 0.70 * s, 0.85 * s, 0.25 * s, fill=ColorTheme.ACCENT_SKY, width=4)
            # Pencil tip
            self.create_oval(0.36 * s, 0.68 * s, 0.44 * s, 0.76 * s, fill=ColorTheme.ACCENT_CYAN)

        elif self.icon_type == "search":
            # Magnifying glass
            r = int(s * 0.3)
            self.create_oval(0.20 * s, 0.20 * s, 0.20 * s + r, 0.20 * s + r, outline=c, width=2)
            self.create_line(0.20 * s + r - 3, 0.20 * s + r - 3, 0.80 * s, 0.80 * s, fill=c, width=3)

    def create_round_rect(self, x1, y1, x2, y2, radius=5, **kwargs):
        """Draw a rounded rectangle helper"""
        points = [x1+radius, y1,
                  x1+radius, y1,
                  x2-radius, y1,
                  x2-radius, y1,
                  x2, y1,
                  x2, y1+radius,
                  x2, y1+radius,
                  x2, y2-radius,
                  x2, y2-radius,
                  x2, y2,
                  x2-radius, y2,
                  x2-radius, y2,
                  x1+radius, y2,
                  x1+radius, y2,
                  x1, y2,
                  x1, y2-radius,
                  x1, y2-radius,
                  x1, y1+radius,
                  x1, y1+radius,
                  x1, y1]
        return self.create_polygon(points, **kwargs)

class AnimatedPlaneCanvas(ctk.CTkCanvas):
    """Custom Hero banner widget showing a flying jet with smooth smoke particle systems"""
    def __init__(self, parent, height=180, bg_color=ColorTheme.BG_CARD, **kwargs):
        super().__init__(parent, height=height, bg=bg_color, highlightthickness=0, **kwargs)
        self.height = height
        self.bg_color = bg_color
        self.plane_x = -100
        self.plane_y = height / 2
        self.time = 0
        self.particles = [] # Holds smoke trails
        self.stars = [] # Ambient drifting stars
        self.generate_stars()
        self.animate()
        
    def generate_stars(self):
        # Generate floating background dots
        import random
        for _ in range(30):
            self.stars.append({
                "x": random.randint(0, 1200),
                "y": random.randint(10, self.height - 10),
                "speed": random.uniform(0.2, 0.8),
                "radius": random.uniform(1.0, 2.5),
                "color": random.choice(["#334155", "#475569", "#64748B"])
            })

    def draw_banner(self):
        self.delete("all")
        w = self.winfo_width()
        if w < 100:
            w = 1200 # Fallback default
            
        # Draw background drifting stars
        for star in self.stars:
            star["x"] -= star["speed"]
            if star["x"] < -10:
                star["x"] = w + 10
            self.create_oval(
                star["x"] - star["radius"], star["y"] - star["radius"],
                star["x"] + star["radius"], star["y"] + star["radius"],
                fill=star["color"], outline=""
            )
            
        # Calculate next plane position
        self.time += 0.05
        self.plane_x += 4.5
        if self.plane_x > w + 120:
            self.plane_x = -100
            
        # Wave curve motion
        self.plane_y = (self.height / 2) + 35 * math.sin(self.time)
        
        # Add particles from jet engine exhaust
        # Plane tail is around plane_x - 35
        if int(self.time * 20) % 2 == 0:
            self.particles.append({
                "x": self.plane_x - 30,
                "y": self.plane_y,
                "radius": 4.0,
                "life": 1.0, # Decrements to 0
                "vy": (math.sin(self.time) * 0.5) + (math.sin(self.time * 2) * 0.3)
            })
            
        # Update and draw smoke particles
        alive_particles = []
        for p in self.particles:
            p["x"] -= 2.0 # drift backward
            p["y"] += p["vy"]
            p["radius"] += 0.3 # expand smoke
            p["life"] -= 0.03 # fade away
            
            if p["life"] > 0:
                alive_particles.append(p)
                # Fade color towards the background color
                fill_col = blend_hex_colors(ColorTheme.ACCENT_SKY, self.bg_color, p["life"])
                self.create_oval(
                    p["x"] - p["radius"], p["y"] - p["radius"],
                    p["x"] + p["radius"], p["y"] + p["radius"],
                    fill=fill_col, outline=""
                )
        self.particles = alive_particles
        
        # Draw the airplane vector
        px, py = self.plane_x, self.plane_y
        pts = [
            (px + 45, py),         # Nose
            (px + 10, py - 6),     # Upper fuselage
            (px - 10, py - 30),    # Left Wingtip
            (px - 15, py - 30),    # Left wing edge
            (px - 12, py - 5),     # Left wing back
            (px - 35, py - 5),     # Tail body left
            (px - 45, py - 18),    # Tail wingtip left
            (px - 48, py - 18),    # Tail wing edge left
            (px - 45, py),         # Tail back center
            (px - 48, py + 18),    # Tail wing edge right
            (px - 45, py + 18),    # Tail wingtip right
            (px - 35, py + 5),     # Tail body right
            (px - 12, py + 5),     # Right wing back
            (px - 15, py + 30),    # Right wing edge
            (px - 10, py + 30),    # Right Wingtip
            (px + 10, py + 6),     # Lower fuselage
        ]
        
        # Draw glowing exhaust flame
        exhaust_pts = [
            (px - 45, py - 2),
            (px - 60 - 15 * math.sin(self.time * 5), py),
            (px - 45, py + 2)
        ]
        self.create_polygon(exhaust_pts, fill=ColorTheme.DANGER, outline="")
        
        # Draw plane body with glowing border
        self.create_polygon(pts, fill=ColorTheme.BG_DARK, outline=ColorTheme.ACCENT_CYAN, width=2)
        
    def animate(self):
        self.draw_banner()
        self.after(30, self.animate)

class RadarIcon(ctk.CTkCanvas):
    """Animated radar sweep graphic for interactive status viewing"""
    def __init__(self, parent, size=80, bg_color=ColorTheme.BG_CARD, **kwargs):
        super().__init__(parent, width=size, height=size, bg=bg_color, highlightthickness=0, **kwargs)
        self.size = size
        self.bg_color = bg_color
        self.angle = 0
        self.blips = [
            (size * 0.35, size * 0.38, 0.9), # x, y, intensity
            (size * 0.72, size * 0.32, 0.45),
            (size * 0.58, size * 0.76, 0.7)
        ]
        self.animate()
        
    def draw_radar(self):
        self.delete("all")
        r = self.size / 2
        
        # Outer ring, inner ring and grids
        self.create_oval(5, 5, self.size - 5, self.size - 5, outline="#334155", width=1.5)
        self.create_oval(r - 18, r - 18, r + 18, r + 18, outline="#334155", width=1)
        self.create_line(r, 5, r, self.size - 5, fill="#23354E")
        self.create_line(5, r, self.size - 5, r, fill="#23354E")
        
        # Calculate sweeping line endpoint
        rad = math.radians(self.angle)
        x = r + (r - 5) * math.cos(rad)
        y = r - (r - 5) * math.sin(rad)
        
        # Radar sweep light cone line
        self.create_line(r, r, x, y, fill=ColorTheme.ACCENT_CYAN, width=2.5)
        
        # Render glowing radar blips
        for bx, by, intensity in self.blips:
            angle_to_blip = math.degrees(math.atan2(r - by, bx - r)) % 360
            diff = abs(self.angle - angle_to_blip) % 360
            
            # Glow when sweep is close to the blip
            if diff < 15:
                fade = 1.0
            else:
                fade = max(0.1, intensity - (diff / 360.0))
                
            color = blend_hex_colors(ColorTheme.ACCENT_SKY, self.bg_color, fade)
            size_b = 3 if fade <= 0.6 else 5
            
            self.create_oval(bx - size_b, by - size_b, bx + size_b, by + size_b, fill=color, outline="")
            if fade > 0.65:
                # Add fading outer ring glow
                self.create_oval(bx - size_b - 2, by - size_b - 2, bx + size_b + 2, by + size_b + 2, outline=ColorTheme.ACCENT_CYAN, width=1)

    def animate(self):
        self.angle = (self.angle + 3.5) % 360
        self.draw_radar()
        self.after(30, self.animate)

class ToastNotification(ctk.CTkFrame):
    """Slide-down warning/success notification widget replacing popups"""
    def __init__(self, parent, message, toast_type="info", **kwargs):
        # Determine background color based on message type
        bg_col = ColorTheme.ACCENT_CYAN
        if toast_type == "success":
            bg_col = ColorTheme.SUCCESS
        elif toast_type == "error":
            bg_col = ColorTheme.DANGER
        elif toast_type == "warning":
            bg_col = ColorTheme.WARNING
            
        super().__init__(parent, fg_color=bg_col, corner_radius=10, **kwargs)
        self.parent = parent
        
        # Toast Text Label
        self.label = ctk.CTkLabel(
            self,
            text=message,
            font=("Outfit", 13, "bold"),
            text_color="#FFFFFF",
            padx=20,
            pady=10
        )
        self.label.pack()
        
        # Place initially off screen above window
        self.place(relx=0.5, rely=-0.1, anchor="n")
        self.tkraise()
        
        # Trigger slide-down entrance
        self.slide_down()
        
    def slide_down(self):
        steps = 10
        delay = 15
        def anim(step):
            if step > steps:
                # Keep toast visible for 3 seconds, then slide up
                self.after(3000, self.slide_up)
                return
            rely_val = -0.1 + (0.16 * (step / steps)) # Target rest position at rely=0.06
            self.place(relx=0.5, rely=rely_val, anchor="n")
            self.after(delay, lambda: anim(step + 1))
        anim(1)
        
    def slide_up(self):
        steps = 10
        delay = 15
        def anim(step):
            if step > steps:
                self.destroy()
                return
            rely_val = 0.06 - (0.16 * (step / steps))
            self.place(relx=0.5, rely=rely_val, anchor="n")
            self.after(delay, lambda: anim(step + 1))
        anim(1)
