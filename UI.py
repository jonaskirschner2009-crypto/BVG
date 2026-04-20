import customtkinter as ctk
from logic import Ticket

def create_header(master, secoundary_color, accent_color):
     header_frame = ctk.CTkFrame(master, fg_color=secoundary_color, corner_radius=0)
     header_frame.pack(fill="x", padx=0, pady=0)

     title = ctk.CTkLabel( 
          header_frame,
          text = "🚇 BVG TICKETAUTOMAT",
          font=("arial", 26, "bold"),
          text_color=accent_color
     )
     title.pack(pady=18)

     subtitle = ctk.CTkLabel(
          header_frame,
          text = " Digitaler Fahrscheinverkauf",
          font=("arial", 11),
          text_color="#aaaaaa"
    )
     subtitle.pack(pady=(0, 15))

     return header_frame


class TicketPopup(ctk.CTkToplevel):
    def __init__(self, master, tickets, gesamtpreis):
        super().__init__(master)
        self.title("Druckvorgang...")
        self.geometry("400x600")
        self.configure(fg_color="#f0f0f0")
        
       # 1. Tickets gruppieren
        self.gruppen = {}
        for t in tickets:
            info = t.get_info() # Holt " einzelfahrschein (AB)" oder ähnliches
            self.gruppen[info] = self.gruppen.get(info, 0) + 1

        # 2. Header erstellen (Grid)
        ctk.CTkLabel(self, text="BVG Quittung", font=("Courier", 20,"bold")).grid(row=0, column=0, columnspan=3, pady=20) 

def create_selection_area(master, colors, variables, commands):
     #Hauptrahmen
     selection_frame = ctk.CTkFrame(master, fg_color=colors["secondary"],corner_radius=12)
     selection_frame.pack(fill="x", pady=(0, 15))

    # --- ZONEN ---
     ctk.CTkLabel(selection_frame, text="📍 Tarifzone wählen:",
                 font=("arial", 13, "bold")).pack(anchor="w", padx=15, pady=(15, 10))

     zone_frame = ctk.CTkFrame(selection_frame, fg_color=colors["secondary"])
     zone_frame.pack(fill="x", padx=15, pady=(0, 15))

     for zone in ["AB", "ABC"]:
            ctk.CTkRadioButton(
                 zone_frame, text=zone, variable=variables["zone"], value=zone,
                 command=commands["zone_changed"], fg_color=colors["primary"]
            ).pack(side="left", padx=8)
    
    # --- Tickettyp ---
     ctk.CTkLabel(selection_frame, text=" 🎫 Tickettyp wählen:",
                 font=("arial", 13, "bold")).pack(anchor="w", padx=15, pady=(0, 10))

     ticket_frame = ctk.CTkFrame(selection_frame, fg_color=colors["secondary"])
     ticket_frame.pack(fill="x", padx=15, pady=(0, 15))

     for ticket in ["Einzelfahrschein", "Kurzstrecke", "Tageskarte", "4-Fahrten-Karte"]:
            ctk.CTkRadioButton(
                 ticket_frame, text=ticket, variable=variables["ticket"], value=ticket,
                 command=commands["ticket_changed"], fg_color=colors["primary"]
            ).pack(side="left", padx=8)

        # --- Ermäßigt ---
     ctk.CTkCheckBox(
             selection_frame, 
             text="👥 Ermäßigt (Schüler, Azubis, Senioren)",
             variable=variables["ermassigt"], 
             command=commands["ermassigt_changed"],
             text_color=colors['accent'], 
             font =("arial", 12, "bold")
        ).pack(anchor="w", padx=15, pady=(0, 15))

     return selection_frame

def create_cart_item(master, ticket_info, colors):
    # Ein kleiner Rahmen für das einzelne Ticket (die Karte)
    item_frame = ctk.CTkFrame(master, fg_color="#1a1a1a", corner_radius=10, height=70)
    item_frame.pack(fill="x", padx=10, pady=5)
    
    # Blaues Icon-Viereck (wie im Beispielbild)
    icon_label = ctk.CTkLabel(item_frame, text="🎫", font=("Arial", 24), 
                              fg_color="#0066cc", width=50, height=50, corner_radius=8)
    icon_label.pack(side="left", padx=12, pady=10)
    
    # Text-Bereich (Name und Zone)
    text_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
    text_frame.pack(side="left", fill="both", expand=True, padx=5)
    
    ctk.CTkLabel(text_frame, text=ticket_info['name'], font=("Arial", 14, "bold"), 
                 text_color="white").pack(anchor="w", pady=(10, 0))
    ctk.CTkLabel(text_frame, text=ticket_info['zone'], font=("Arial", 11), 
                 text_color="#aaaaaa").pack(anchor="w")

    # Preis-Bereich (ganz rechts)
    ctk.CTkLabel(item_frame, text=f"{ticket_info['preis']:.2f} €", font=("Arial", 15, "bold"), 
                 text_color=colors["accent"]).pack(side="right", padx=20)
    
    return item_frame

def create_receipt_item(master, ticket_info):
     # Ein kleiner Rahmen für das  Ticket auf der Quittung  
        item_frame = ctk.CTkFrame(master, fg_color="#121212", corner_radius=8, border_width=0, border_color="#00cc44")
        item_frame.pack(fill="x", padx=15, pady=5)

        #grüner Haken statt Ticket-Icon
        icon_label = ctk.CTkLabel(item_frame, text="✅", font=("Arial", 20),
                                    text_color="#00cc44", width=40)
        icon_label.pack(side="left", padx=10)

        # Text-Bereich 
        text_frame = ctk.CTkFrame(item_frame, fg_color="transparent")
        text_frame.pack(side="left", fill="both", expand=True)

        ctk.CTkLabel(text_frame, text=ticket_info['name'], font=("Arial", 12, "bold"),
                     text_color="white").pack(anchor="w", pady=(5, 0))
        ctk.CTkLabel(text_frame, text=ticket_info['zone'], font=("Arial", 10),
                     text_color="#888888").pack(anchor="w")
        
                        
        # Preis-Bereich (ganz rechts)
        ctk.CTkLabel(item_frame, text=f"{ticket_info['preis']:.2f} €", font=("Arial", 12, "bold"),
                      text_color="#00cc44").pack(side="right", padx=15)


def starte_druck(self):
        # Wir simulieren den Druckvorgang mit einem Popup
        popup = TicketPopup(self, self.warenkorb.tickets, self.warenkorb.get_gesamtpreis())
