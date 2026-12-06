
import os
import mysql.connector
from flask import Flask, jsonify

app = Flask(__name__)


# Home endpoint
@app.route("/")
def home():
    return jsonify({
        "message": "Retail Marketplace Application"
    }), 200


# Health endpoint
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    }), 200


# Database connection
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "retail-db"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME", "retailmarket"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        connection_timeout=5
    )


# Database health check
@app.route("/db-health")
def db_health():
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        cursor.fetchone()

        return jsonify({"database": "connected"}), 200

    except mysql.connector.Error:
        app.logger.exception("Database connection failed")
        return jsonify({"database": "unavailable"}), 503

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
