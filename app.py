from flask import Flask,render_template,request,redirect,url_for

import os
import sqlite3
import psycopg2

DATABASE_URL = os.environ.get("DATABASE_URL")
app=Flask (__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login",methods=['GET','POST'])
def login():
    if request.method =="POST":
        email = request.form['email']
        password = request.form['pas']
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()
        cur.execute("select * from users where email=%s and password=%s",(email,password))
        users= cur.fetchone()
        if users:
            return render_template("dashboard.html")
        else:
            msg="invalid user"
    
    return render_template("login.html")



@app.route("/signup",methods=["GET","POST"])
def signup():
    if request.method=="POST":
        email= request.form["abc"]
        password= request.form["pas"]
        conn = psycopg2.connect(DATABASE_URL)
        cur = conn.cursor()
        cur.execute("""
        INSERT INTO users (email, password)
        VALUES (%s, %s)
        """ , (email, password))
        conn.commit()
        cur.close()
        conn.close()
        return redirect(url_for("login"))
    return render_template("signup.html")


if __name__=="__main__":
    app.run(debug=True)