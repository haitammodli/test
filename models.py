from datetime import datetime

class Reservation:
    def __init__(self, room_name, start_time, end_time):
        self.room_name = room_name
        self.start_time = start_time
        self.end_time = end_time

class ReservationSystem:
    def __init__(self):
        self.reservations = []

    def is_conflict(self, new_reservation):
        for res in self.reservations:
            if res.room_name == new_reservation.room_name:
                # Check for overlap
                # Overlap exists if (StartA < EndB) and (EndA > StartB)
                if new_reservation.start_time < res.end_time and new_reservation.end_time > res.start_time:
                    return True
        return False

    def add_reservation(self, room_name, start_time, end_time):
        new_res = Reservation(room_name, start_time, end_time)
        if self.is_conflict(new_res):
            return False, "Conflit détecté : La salle est déjà réservée pour ce créneau horaire."
        self.reservations.append(new_res)
        return True, "Réservation ajoutée avec succès."
