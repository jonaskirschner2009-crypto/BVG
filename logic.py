# ============================================================================
# BVG-TICKETAUTOMAT: GESCHÄFTSLOGIK (logic.py)
# Das HERZSTÜCK des Programms - hier passiert die echte Programmierung!
# ============================================================================

# DATENBANK: Preise für alle Tickettypen und Zonen
# Das ist wie eine Tabelle in einer HTML-Datei – nur in Python
# Wir nutzen ein DICTIONARY (ähnlich wie JSON in JavaScript)

TICKET_PREISE = {
    # Format: "Tickettyp_Zone": Preis in Euro
    # -------- EINZELFAHRSCHEIN --------
    "Einzelfahrschein_AB": 4.00,
    "Einzelfahrschein_AB_ermassigt": 2.50,
    "Einzelfahrschein_ABC": 5.00,
    "Einzelfahrschein_ABC_ermassigt": 3.50,
    
    # -------- KURZSTRECKE --------
    "Kurzstrecke_AB": 2.80,
    "Kurzstrecke_AB_ermassigt": 1.90,
    # -------- TAGESKARTE --------
    "Tageskarte_AB": 11.20,
    "Tageskarte_AB_ermassigt": 7.40,
    "Tageskarte_ABC": 12.90,
    "Tageskarte_ABC_ermassigt": 8.00,
    # -------- 4-Fahrten-Karten --------
    "4-Fahrten-Karte_AB": 12.40,
    "4-Fahrten-Karte_AB_ermassigt": 7.40,
    "4-Fahrten-Karte_ABC": 16.80,
    "4-Fahrten-Karte_ABC_ermassigt": 11.60,
}




# ============================================================================
# KLASSE: Ticket
# Ein einzelnes Ticket mit seinen Eigenschaften
# ============================================================================

class Ticket:
    """
    Repräsentiert ein EINZELNES Ticket.
    
    Vergleich zu HTML/CSS:
    - Ein Ticket ist wie ein <div class="ticket"> mit Daten
    - Die Eigenschaften (ticket_type, zone) sind wie CSS-Klassen
    """
    
    def __init__(self, ticket_type, zone, ermassigt=False):
     
        
        # Speichere die Eigenschaften des Tickets
        self.ticket_type = ticket_type      # Welcher Tickettyp?
        self.zone = zone                    # Welche Zone?
        self.ermassigt = ermassigt          # Ermäßigt ja/nein?
        
        # Berechne den Preis SOFORT (nicht später!)
        self.preis = self._berechne_preis()
    
    def _berechne_preis(self):
        """
        Berechnet den Preis für DIESES Ticket.
        
        Logik:
        1. Hole den Basis-Preis aus der Datenbank
        2. Wenn ermäßigt: Wende den Rabatt an
        3. Gib den finalen Preis zurück
        """
        
       # Basic-Key erstellen
        key = f"{self.ticket_type}_{self.zone}"
        
       # Wenn ermäßigt ausgewählt wurde, hänge wir das Wort einfch dran
        if self.ermassigt:
            key += "_ermassigt"
        
        # Jetzt suchen wir genau diesen Key im Dictionary
        return TICKET_PREISE.get(key, 0) 
        
    
    def get_info(self):
        """
        Gibt Informationen über dieses Ticket zurück.
        (Benutzt für die Anzeige im Warenkorb)
        """
        
        # Baue einen Text zusammen
        text = f"{self.ticket_type} ({self.zone})"
        
        # Füge "(ermäßigt)" hinzu, wenn relevant
        if self.ermassigt:
            text += " - ERMÄSSIGT"
        
        return text


# ============================================================================
# KLASSE: Warenkorb
# Das Shopping-Cart-System – wie in jedem Online-Shop
# ============================================================================

class Warenkorb:
    """
    Der Warenkorb speichert alle Tickets, die der Kunde kaufen möchte.
    
    Vergleich zu HTML/CSS:
    - Ein Warenkorb ist wie ein <ul> Liste mit <li> Elementen
    - Jedes Ticket ist ein <li>
    """
    
    def __init__(self):
        """
        Erstelle einen leeren Warenkorb
        self.tickets ist eine LISTE (wie ein Array in JavaScript)
        """
        self.tickets = []
    
    def ticket_hinzufuegen(self, ticket):
        """
        Fügt ein Ticket zum Warenkorb hinzu.
        
        Parameter:
        - ticket: Ein Ticket-Objekt (siehe Klasse Ticket oben)
        """
        
        # Append = hinzufügen am Ende der Liste
        # (Wie array.push() in JavaScript)
        self.tickets.append(ticket)
    
    def ticket_entfernen(self, index):
        """
        Entfernt ein Ticket aus dem Warenkorb.
        
        Parameter:
        - index: Die Position des Tickets (0 = erstes, 1 = zweites, etc.)
        """
        
        # Prüfe, ob der Index gültig ist
        # (Nicht aus dem Array herauslaufen!)
        if 0 <= index < len(self.tickets):
            # Entferne das Ticket bei dieser Position
            # (Wie array.splice() in JavaScript)
            del self.tickets[index]
            return True
        return False
    
    def get_gesamtpreis(self):
        """
        Berechnet den GESAMTPREIS aller Tickets im Warenkorb.
        
        Logik:
        - Gehe durch ALLE Tickets
        - Addiere ihre Preise zusammen
        - Gib die Summe zurück
        """
        
        # Starte mit 0 €
        gesamt = 0
        
        # Schleife: Für JEDES Ticket im Warenkorb...
        for ticket in self.tickets:
            # Addiere seinen Preis hinzu
            gesamt += ticket.preis
        
        # Alternative (kompakter) mit Python-Funktion sum():
        # gesamt = sum(ticket.preis for ticket in self.tickets)
        
        # Runde auf 2 Dezimalstellen
        return round(gesamt, 2)
    
    def get_anzahl_tickets(self):
        """
        Gibt die Anzahl der Tickets im Warenkorb zurück.
        """
        return len(self.tickets)
    
    def get_alle_tickets_info(self):
        """
        Gibt eine Liste mit Infos über alle Tickets zurück.
        (Für die Anzeige)
        """
        
        infos = []
        
        # Schleife mit ENUMERATE: Gibt uns Index und Ticket
        # (Wie for...in in JavaScript)
        for index, ticket in enumerate(self.tickets):
            info = f"({index + 1}) {ticket.get_info()} - {ticket.preis}€"
            infos.append(info)
        
        return infos
    
    def leeren(self):
        """
        Leert den kompletten Warenkorb.
        (Nach erfolgreichem Kauf)
        """
        self.tickets = []


# ============================================================================
# KLASSE: Bezahlung
# Simuliert den Bezahlvorgang
# ============================================================================

class Bezahlung:
    """
    Handhabt Münzeingabe und Kartenzahlung.
    
    Das ist wie ein Payment-Gateway in einer Online-Webseite,
    nur vereinfacht!
    """
    
    def __init__(self, gesamtbetrag):
        """
        Erstelle ein Bezahlungs-Objekt.
        
        Parameter:
        - gesamtbetrag: Die zu zahlende Summe in Euro
        """
        self.gesamtbetrag = gesamtbetrag
        self.bezahlter_betrag = 0  # Noch nichts gezahlt
        self.zahlungsart = None    # Noch nicht festgelegt
    
    def muenze_einwerfen(self, betrag):
        """
        Simuliert das Einwerfen von Münzen.
        
        Parameter:
        - betrag: Münzbetrag in Euro (z.B. 0.50, 1.00, 2.00)
        """
        
        # Addiere die Münze zum bisherigen Betrag
        self.bezahlter_betrag += betrag
        
        # Gib Feedback
        noch_zu_zahlen = self.gesamtbetrag - self.bezahlter_betrag
        
        if noch_zu_zahlen > 0:
            return f"✓ {betrag}€ eingegeben. Noch {noch_zu_zahlen:.2f}€ zu zahlen."
        elif noch_zu_zahlen == 0:
            return f"✓ Perfekt! {self.gesamtbetrag}€ bezahlt. Vielen Dank!"
        else:
            # Zu viel gezahlt – Rückgeld berechnen
            rueckgeld = abs(noch_zu_zahlen)
            return f"✓ Danke! Rückgeld: {rueckgeld:.2f}€"
    
    def karte_zahlen(self):
        """
        Zahlt mit Karte (Simulation).
        """
        self.zahlungsart = "Karte"
        self.bezahlter_betrag = self.gesamtbetrag
        return "✓ Kartenzahlung erfolgreich!"
    
    def ist_bezahlt(self):
        """
        Prüft, ob der Gesamtbetrag bezahlt wurde.
        """
        return self.bezahlter_betrag >= self.gesamtbetrag
    
    def get_rueckgeld(self):
        """
        Berechnet das Rückgeld.
        """
        return max(0, self.bezahlter_betrag - self.gesamtbetrag)


# ============================================================================
# KLASSE: Ticketdrucker
# Erzeugt die Bestätigung/den "Druck"
# ============================================================================

class Ticketdrucker:
    """
    Erzeugt eine schöne Bestätigung für den Kunden.
    (In Echt würde ein Drucker das ausdrucken)
    """
    
    @staticmethod
    def erstelle_bestaetigung(warenkorb, bezahlung):
        """
        Erstellt eine schöne Bestätigungs-Quittung.
        
        Parameter:
        - warenkorb: Das Warenkorb-Objekt mit allen Tickets
        - bezahlung: Das Bezahlungs-Objekt mit Zahlungsinfo
        
        Return:
        - Ein formatierter Text (String) mit der Quittung
        """
        
        # Quittung mit besserer Formatierung
        quittung = ""
        quittung += "✅ ZAHLUNG ERFOLGREICH!\n\n"
        quittung += "━" * 45 + "\n"
        quittung += "  🚇 BVG TICKETAUTOMAT - QUITTUNG\n"
        quittung += "━" * 45 + "\n\n"
        
        quittung += "📋 GEKAUFTE TICKETS:\n"
        quittung += "─" * 45 + "\n"
        
        for i, ticket in enumerate(warenkorb.tickets, 1):
            quittung += f"  {i}. {ticket.get_info()}\n"
            quittung += f"     Preis: {ticket.preis:>6.2f} €\n"
        
        quittung += "─" * 45 + "\n"
        quittung += f"  💰 GESAMTPREIS: {warenkorb.get_gesamtpreis():>28.2f} €\n"
        quittung += "─" * 45 + "\n\n"
        
        quittung += "💳 ZAHLUNGSMITTEL:\n"
        quittung += f"  Art: {bezahlung.zahlungsart}\n"
        quittung += f"  Gezahlt: {bezahlung.bezahlter_betrag:.2f} €\n"
        
        if bezahlung.get_rueckgeld() > 0:
            quittung += f"  Rückgeld: {bezahlung.get_rueckgeld():.2f} €\n"
        
        quittung += "\n━" * 45 + "\n"
        quittung += "  Danke, dass du die BVG nutzt! 🚇\n"
        quittung += "━" * 45 + "\n"
        
        return quittung