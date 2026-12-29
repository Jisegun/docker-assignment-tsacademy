
from flask import Flask, request, render_template_string
import redis
import hashlib
import os
import json
from datetime import datetime

app = Flask(__name__)

# Connect to Redis using the Docker service name
redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    decode_responses=True
)

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Love Calculator</title>
    <style>
        * { box-sizing: border-box; }
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #ff758c, #8e44ad);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            margin: 0;
            padding: 20px;
        }
        .container {
            background: white;
            padding: 35px;
            border-radius: 20px;
            width: 100%;
            max-width: 430px;
            text-align: center;
            box-shadow: 0 10px 35px rgba(0,0,0,.2);
        }
        h1 { color: #e84373; }
        input {
            width: 100%;
            padding: 13px;
            margin: 10px 0;
            border: 1px solid #ddd;
            border-radius: 8px;
            font-size: 16px;
        }
        button {
            width: 100%;
            padding: 14px;
            background: #e84373;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
            margin-top: 10px;
        }
        button:hover { background: #c0395c; }
        .result {
            margin-top: 22px;
            color: #e84373;
            font-size: 22px;
            font-weight: bold;
        }
        .history {
            text-align: left;
            margin-top: 25px;
            font-size: 13px;
        }
        .history li { margin: 8px 0; }
        .note { color: #777; font-size: 12px; }
    </style>
</head>
<body>
    <div class="container">
        <h1>❤️ Love Calculator ❤️</h1>
        <p>Discover your love compatibility!</p>

        <form method="POST">
            <input type="text" name="name1"
                   placeholder="Enter first person's name"
                   value="{{ name1 }}" required maxlength="50">

            <input type="text" name="name2"
                   placeholder="Enter second person's name"
                   value="{{ name2 }}" required maxlength="50">

            <button type="submit">Calculate Love</button>
        </form>

        {% if result is not none %}
        <div class="result">
            {{ name1 }} + {{ name2 }}<br>
            ❤️ {{ result }}% ❤️
        </div>
        {% endif %}

        {% if history %}
        <div class="history">
            <h3>Recent Calculations</h3>
            <ul>
            {% for item in history %}
                <li>{{ item.name1 }} + {{ item.name2 }}
                    = {{ item.result }}%</li>
            {% endfor %}
            </ul>
        </div>
        {% endif %}

        <p class="note">For entertainment purposes only.</p>
    </div>
</body>
</html>
"""


def calculate_love(name1, name2):
    # Generate a consistent result for the same pair of names
    names = sorted([
        name1.strip().lower(),
        name2.strip().lower()
    ])

    combined = "|".join(names)
    hashed = hashlib.sha256(combined.encode()).hexdigest()

    return int(hashed[:8], 16) % 101


@app.route("/", methods=["GET", "POST"])
def home():
    name1 = ""
    name2 = ""
    result = None

    if request.method == "POST":
        name1 = request.form.get("name1", "").strip()
        name2 = request.form.get("name2", "").strip()

        if not name1 or not name2:
            return "Please enter both names.", 400

        if len(name1) > 50 or len(name2) > 50:
            return "Names must not exceed 50 characters.", 400

        result = calculate_love(name1, name2)

        record = {
            "name1": name1,
            "name2": name2,
            "result": result,
            "date": datetime.now().isoformat()
        }

        redis_client.lpush("love_history", json.dumps(record))
        redis_client.ltrim("love_history", 0, 9)

    stored_history = redis_client.lrange("love_history", 0, 9)
    history = [json.loads(item) for item in stored_history]

    return render_template_string(
        HTML,
        name1=name1,
        name2=name2,
        result=result,
        history=history
    )


@app.route("/health")
def health():
    redis_client.ping()
    return {"status": "healthy", "redis": "connected"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
