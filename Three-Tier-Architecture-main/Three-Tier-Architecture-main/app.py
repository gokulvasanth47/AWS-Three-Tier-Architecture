
import os
from flask import Flask, request, jsonify
import pymysql

app = Flask(__name__)

def get_db_connection():
    return pymysql.connect(
        host=os.environ["DB_HOST"],
        user=os.getenv("DB_USER", "admin"),
        password=os.environ["DB_PASSWORD"],
        db=os.getenv("DB_NAME", "feedbackdb"),
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route('/')
def health():
    return jsonify({'status': 'Flask is running'})

@app.route('/submit', methods=['POST'])
def submit():
    data = request.get_json(silent=True) or {}

    required = ['name', 'email', 'feedback']
    if not all(data.get(field) for field in required):
        return jsonify({'error': 'Missing required fields'}), 400

    conn = get_db_connection()
    try:
        with conn.cursor() as cur:
            cur.execute(
                'INSERT INTO feedback (name, email, feedback) VALUES (%s, %s, %s)',
                (data['name'], data['email'], data['feedback'])
            )
        conn.commit()
    finally:
        conn.close()

    return jsonify({'message': 'Feedback submitted successfully!'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
