from flask import Flask, render_template, request, flash, redirect, url_for
from models import ReservationSystem
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'supersecretkey'

system = ReservationSystem()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        room_name = request.form['room_name']
        start_str = request.form['start_time']
        end_str = request.form['end_time']
        
        try:
            start_time = datetime.strptime(start_str, '%Y-%m-%dT%H:%M')
            end_time = datetime.strptime(end_str, '%Y-%m-%dT%H:%M')
            
            if start_time >= end_time:
                flash("L'heure de fin doit être postérieure à l'heure de début", "error")
            else:
                success, message = system.add_reservation(room_name, start_time, end_time)
                if success:
                    flash(message, "success")
                else:
                    flash(message, "error")
        except ValueError:
             flash("Format de date invalide", "error")
        
        return redirect(url_for('index'))

    # Sort reservations by start time for better display
    sorted_reservations = sorted(system.reservations, key=lambda x: x.start_time)
    return render_template('index.html', reservations=sorted_reservations)

if __name__ == '__main__':
    app.run(debug=True)
