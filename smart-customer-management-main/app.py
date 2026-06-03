from flask import Flask, render_template, request, redirect
import sqlite3

from services.ml_service import predict_segment

app = Flask(__name__)

DB_PATH = "database/customer.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/")
def home():

    conn = get_connection()

    customers = conn.execute(
        "SELECT * FROM customers"
    ).fetchall()

    conn.close()

    return render_template(
        "index.html",
        customers=customers
    )


@app.route("/add", methods=["GET", "POST"])
def add_customer():

    if request.method == "POST":

        name = request.form["name"]
        age = int(request.form["age"])
        gender = request.form["gender"]
        salary = float(request.form["salary"])
        city = request.form["city"]
        email = request.form["email"]

        segment = predict_segment(
            age,
            gender,
            salary,
            city
        )

        conn = get_connection()

        conn.execute(
            """
            INSERT INTO customers
            (
                name,
                age,
                gender,
                salary,
                city,
                email,
                segment
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                name,
                age,
                gender,
                salary,
                city,
                email,
                segment
            )
        )

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template(
        "add_customer.html"
    )


@app.route("/delete/<int:id>")
def delete_customer(id):

    conn = get_connection()

    conn.execute(
        "DELETE FROM customers WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect("/")


@app.route("/edit/<int:id>",
           methods=["GET", "POST"])
def edit_customer(id):

    conn = get_connection()

    if request.method == "POST":

        name = request.form["name"]
        age = int(request.form["age"])
        gender = request.form["gender"]
        salary = float(request.form["salary"])
        city = request.form["city"]
        email = request.form["email"]

        segment = predict_segment(
            age,
            gender,
            salary,
            city
        )

        conn.execute(
            """
            UPDATE customers
            SET
            name=?,
            age=?,
            gender=?,
            salary=?,
            city=?,
            email=?,
            segment=?
            WHERE id=?
            """,
            (
                name,
                age,
                gender,
                salary,
                city,
                email,
                segment,
                id
            )
        )

        conn.commit()
        conn.close()

        return redirect("/")

    customer = conn.execute(
        "SELECT * FROM customers WHERE id=?",
        (id,)
    ).fetchone()

    conn.close()

    return render_template(
        "edit_customer.html",
        customer=customer
    )


if __name__ == "__main__":
    app.run(debug=True)