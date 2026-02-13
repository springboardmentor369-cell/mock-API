from flask import Flask, jsonify
import random
from datetime import datetime, timedelta

app = Flask(__name__)

@app.route('/api/tickets', methods=['GET'])
def get_tickets():
    tickets = []

    priorities = ["low", "normal", "high", "urgent"]
    categories = ["Login Issue", "Server Down", "Integration Bug", "Security Alert"]
    countries = ["USA", "India", "UK", "Germany"]

    for i in range(50):
        ticket = {
            "ticket_id": 1000 + i,
            "created_at": (datetime.now() - timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d"),
            "priority": random.choice(priorities),
            "status": random.choice(["open", "pending", "solved"]),
            "category": random.choice(categories),
            "country": random.choice(countries),
            "resolution_time": random.randint(1, 10)
        }
        tickets.append(ticket)

    return jsonify({"tickets": tickets})

if __name__ == '__main__':
    app.run(debug=True)
