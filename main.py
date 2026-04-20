import customtkinter as ctk
from logic import Ticket, Warenkorb, Bezahlung, Ticketdrucker
from UI import create_header, create_selection_area, create_cart_item, create_receipt_item

class TicketAutomat:
    def __init__(self):
        self.warenkorb = Warenkorb()
        self.bezahlung = None
        self.reset_timer = None
        self.print_progress = 0
        
        self.root = ctk.CTk()
        self.root.title("🚇 BVG Ticketautomat")
        self.root.geometry("750x950")
        self.root.configure(fg_color="#0f0f0f")
        
        self.primary = "#0084ff"
        self.secondary = "#1f1f1f"
        self.accent = "#ffd700"
        self.text = "#ffffff"
        self.success = "#00cc44"
        
        self.zone_var = ctk.StringVar(value="AB")
        self.ticket_var = ctk.StringVar(value="Einzelfahrschein")
        self.ermassigt_var = ctk.BooleanVar(value=False)
        self.selected_ticket_type = "Einzelfahrschein"
        self.selected_zone = "AB"
        self.ermassigt = False
        
        self.setup_ui()
        self.update_price()
    
    def setup_ui(self):
        self.header = create_header(self.root, self.secondary, self.accent)
        self.main_frame = ctk.CTkScrollableFrame(self.root, fg_color="#0f0f0f", corner_radius=0)
        self.main_frame.pack(fill="both", expand=True, padx=15, pady=15)
        
        farben_paket = {
            "primary": self.primary,
            "secondary": self.secondary,
            "accent": self.accent
        }
        variables_paket = {
            "zone": self.zone_var,
            "ticket": self.ticket_var,
            "ermassigt": self.ermassigt_var
        }
        befehle_paket = {
            "zone_changed": self.zone_changed,
            "ticket_changed": self.ticket_changed,
            "ermassigt_changed": self.ermassigt_changed
        }

        self.selected_area = create_selection_area(
            self.main_frame,
            colors=farben_paket,
            variables=variables_paket,
            commands=befehle_paket
        )

        price_box = ctk.CTkFrame(self.main_frame, fg_color=self.primary, corner_radius=10)
        price_box.pack(fill="x", pady=(0, 15))
        
        self.price_label = ctk.CTkLabel(price_box, text="Preis: 2.90 €", font=("Arial", 24, "bold"), text_color="#fff")
        self.price_label.pack(pady=20)
        
        add_btn = ctk.CTkButton(self.main_frame, text="➕ Zum Warenkorb hinzufügen", 
                               font=("Arial", 13, "bold"), fg_color=self.primary, hover_color="#0066cc",
                               command=self.add_to_cart, height=45, corner_radius=8)
        add_btn.pack(fill="x", pady=(0, 15))
        
        cart_box = ctk.CTkFrame(self.main_frame, fg_color=self.secondary, corner_radius=12)
        cart_box.pack(fill="x", pady=(0, 15))
        
        cart_title = ctk.CTkLabel(cart_box, text="🛒 Ihr Warenkorb:", font=("Arial", 13, "bold"), text_color=self.text)
        cart_title.pack(anchor="w", padx=15, pady=(15, 10))
        
        self.cart_container = ctk.CTkScrollableFrame(
            cart_box, 
            height=250, 
            fg_color="#0a0a0a",
            label_text="Deine Tickets",
            label_text_color=self.accent,
            label_font=("Arial", 12, "bold")
        )
        self.cart_container.pack(fill="x", padx=15, pady=10)

        total_box = ctk.CTkFrame(cart_box, fg_color="#0a0a0a", corner_radius=8)
        total_box.pack(fill="x", padx=15, pady=(0, 15))
        
        self.total_label = ctk.CTkLabel(total_box, text="💰 Gesamtpreis: 0.00 €", 
                                       font=("Arial", 15, "bold"), text_color=self.accent)
        self.total_label.pack(pady=12)
        
        pay_box = ctk.CTkFrame(self.main_frame, fg_color=self.secondary, corner_radius=12)
        pay_box.pack(fill="x", pady=(0, 15))
        
        pay_title = ctk.CTkLabel(pay_box, text="💳 Bezahlung:", font=("Arial", 13, "bold"), text_color=self.text)
        pay_title.pack(anchor="w", padx=15, pady=(15, 10))
        
        coin_frame = ctk.CTkFrame(pay_box, fg_color=self.secondary)
        coin_frame.pack(fill="x", padx=15, pady=(0, 10))
        
        for amount in [0.50, 1.00, 2.00, 5.00, 10.00]:
            btn = ctk.CTkButton(coin_frame, text=f"{amount}€", font=("Arial", 10, "bold"),
                               fg_color="#333333", hover_color=self.primary, 
                               command=lambda a=amount: self.add_coin(a), width=50, height=40)
            btn.pack(side="left", padx=4)
        
        card_btn = ctk.CTkButton(pay_box, text="💳 Mit Karte zahlen", font=("Arial", 12, "bold"),
                                fg_color=self.success, hover_color="#009933", command=self.pay_with_card,
                                height=40, corner_radius=8)
        card_btn.pack(fill="x", padx=15, pady=(0, 15))
        
        receipt_box = ctk.CTkFrame(self.main_frame, fg_color=self.secondary, corner_radius=12)
        receipt_box.pack(fill="both", expand=True, pady=(0, 15))
        
        self.receipt_container = ctk.CTkScrollableFrame(
            receipt_box,
            height=200,
            fg_color="#0a0a0a",
            label_text="Offizieller Beleg",
            label_text_color="#00cc44",
        )
        self.receipt_container.pack(fill="both", expand=True, padx=15, pady=10)

        reset_btn = ctk.CTkButton(self.main_frame, text="🔄 Neuer Kauf", font=("Arial", 12, "bold"),
                                 fg_color="#444444", hover_color=self.primary, command=self.new_purchase,
                                 height=40, corner_radius=8)
        reset_btn.pack(fill="x", pady=(0, 15))
    
    def zone_changed(self):
        self.selected_zone = self.zone_var.get()
        self.update_price()
    
    def ticket_changed(self):
        self.selected_ticket_type = self.ticket_var.get()
        self.update_price()
    
    def ermassigt_changed(self):
        self.ermassigt = self.ermassigt_var.get()
        self.update_price()

    def update_price(self):
        self.selected_zone = self.zone_var.get()
        self.selected_ticket_type = self.ticket_var.get()
        self.ermassigt = self.ermassigt_var.get()

        ticket = Ticket(self.selected_ticket_type, self.selected_zone, self.ermassigt)
        self.price_label.configure(text=f"Preis: {ticket.preis:.2f} €")
    
    def add_to_cart(self):
        ticket = Ticket(self.selected_ticket_type, self.selected_zone, self.ermassigt)
        self.warenkorb.ticket_hinzufuegen(ticket)
        self.update_cart_display()

    def update_cart_display(self):
        for child in self.cart_container.winfo_children():
            child.destroy()
            
        inventar = {}
        for t in self.warenkorb.tickets:
            schluessel = (t.ticket_type, t.zone, t.ermassigt, t.preis)
            inventar[schluessel] = inventar.get(schluessel, 0) + 1
            
        for (typ, zone, erm, preis), anzahl in inventar.items():
            prefix = f"({anzahl}x) " if anzahl > 1 else ""
            display_name = f"{prefix}{typ}"
            if erm:
                display_name += " (Ermäßigt)"
                
            info = {
                'name': display_name,
                'zone': f"Tarifbereich {zone}",
                'preis': preis * anzahl
            }
            
            create_cart_item(self.cart_container, info, {"accent": self.accent})
            
        gesamt = self.warenkorb.get_gesamtpreis()
        self.total_label.configure(text=f"💰 Gesamtbetrag: {gesamt:.2f} €")

    def add_coin(self, amount):
        if self.warenkorb.get_anzahl_tickets() == 0:
            return
            
        if self.bezahlung is None: 
            self.bezahlung = Bezahlung(self.warenkorb.get_gesamtpreis())
        
        self.bezahlung.muenze_einwerfen(amount)
        
        noch_zu_zahlen = self.bezahlung.gesamtbetrag - self.bezahlung.bezahlter_betrag

        for child in self.receipt_container.winfo_children():
            child.destroy()

        if not self.bezahlung.ist_bezahlt():
            ctk.CTkLabel(
                self.receipt_container, 
                text=f"📥 Eingeworfen: {amount:.2f} €\n⏳ Noch zu zahlen: {noch_zu_zahlen:.2f} €",
                font=("Arial", 14, "bold"), 
                text_color=self.accent
            ).pack(pady=20)
        else:
            self.show_final_receipt()

    def show_final_receipt(self):
        self.receipt_container.configure(
            border_width=2,
            border_color="#00cc44"
        )
        
        for child in self.receipt_container.winfo_children(): 
            child.destroy()

        inventar = {}
        for t in self.warenkorb.tickets:
            schluessel = (t.ticket_type, t.zone, t.ermassigt, t.preis)
            inventar[schluessel] = inventar.get(schluessel, 0) + 1

        for (typ, zone, erm, preis), anzahl in inventar.items():
            name = f"({anzahl}x) {typ}" + (" (Erm)" if erm else "")
            create_receipt_item(self.receipt_container, {'name': name, 'zone': f"Zone {zone}", 'preis': preis * anzahl})

        rueckgeld = self.bezahlung.get_rueckgeld()
        if rueckgeld > 0:
            ctk.CTkLabel(
                self.receipt_container, 
                text=f"💸 Wechselgeld: {rueckgeld:.2f} €",
                text_color="#00cc44", 
                font=("Arial", 14, "bold")
            ).pack(pady=10)

        if self.reset_timer is not None:
            self.root.after_cancel(self.reset_timer)
        self.reset_timer = self.root.after(5000, self.new_purchase)

    def pay_with_card(self):
        if self.warenkorb.get_anzahl_tickets() == 0:
            return

        if self.bezahlung is None:
            self.bezahlung = Bezahlung(self.warenkorb.get_gesamtpreis())

        for child in self.receipt_container.winfo_children():
            child.destroy()

        self.bezahlung.karte_zahlen()
        
        self.animate_print()

    def animate_print(self):
        """Startet die Druck-Animation"""

        canvas = ctk.CTkCanvas(
            self.receipt_container,
            width=400,
            height=200,
            bg="#101010",
            highlightthickness=0
        )
        canvas.pack(pady=20)

        self.print_progress = 0
        self.animate_ticket_print(canvas)

    def animate_ticket_print(self, canvas):
        """Animiert den Druckvorgang Schritt für Schritt"""

        canvas.delete("all")

        self.print_progress += 1

        canvas.create_rectangle(
            50, 50,
            50 + self.print_progress * 3,
            150,
            fill="#00cc44"
        )

        if self.print_progress < 100:
            self.root.after(100, self.animate_ticket_print, canvas)
        else:
            self.show_receipt()

    def show_receipt(self):
        """Zeigt die echte Quittung mit Tickets"""

        for child in self.receipt_container.winfo_children():
            child.destroy()

        inventar = {}
        for t in self.warenkorb.tickets:
            schluessel = (t.ticket_type, t.zone, t.ermassigt, t.preis)
            inventar[schluessel] = inventar.get(schluessel, 0) + 1
        
        for (typ, zone, erm, preis), anzahl in inventar.items():
            name = f"({anzahl}x) {typ}" if anzahl > 1 else typ
            if erm:
                name += " (Erm)"

            info = {'name': name, 'zone': f"Zone {zone}", 'preis': preis * anzahl}
            create_receipt_item(self.receipt_container, info)
        
        success_label = ctk.CTkLabel(
            self.receipt_container,
            text="🎉 ZAHLUNG ERFOLGREICH! Ihre Tickets wurden gedruckt.",
            font=("Arial", 14, "bold"),
            text_color="#00cc44"
        )
        success_label.pack(pady=10)

        if self.reset_timer is not None:
            self.root.after_cancel(self.reset_timer)
        self.reset_timer = self.root.after(5000, self.new_purchase)

    def new_purchase(self):
        """Setzt alles zurück für einen neuen Kauf"""
        self.warenkorb = Warenkorb()
        self.bezahlung = None
        self.reset_timer = None

        for child in self.cart_container.winfo_children():
            child.destroy()
        for child in self.receipt_container.winfo_children():
            child.destroy()
        
        self.receipt_container.configure(border_width=0)
        self.total_label.configure(text="💰 Gesamtbetrag: 0.00 €")

        self.update_price()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = TicketAutomat()
    app.run()