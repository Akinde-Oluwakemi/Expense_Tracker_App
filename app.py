
from flask import Flask,render_template,request,redirect
import sqlite3, os

app = Flask(__name__)
DB="expenses.db"

def init_db():
    conn=sqlite3.connect(DB)
    c=conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS expenses(id INTEGER PRIMARY KEY,name TEXT,amount REAL)")
    conn.commit()
    conn.close()

init_db()

@app.route("/",methods=["GET","POST"])
def index():
    conn=sqlite3.connect(DB)
    c=conn.cursor()
    if request.method=="POST":
        name=request.form["name"]
        amount=request.form["amount"]
        c.execute("INSERT INTO expenses(name,amount) VALUES(?,?)",(name,amount))
        conn.commit()
    expenses=c.execute("SELECT * FROM expenses").fetchall()
    conn.close()
    return render_template("index.html",expenses=expenses)

if __name__=="__main__":
    app.run()
