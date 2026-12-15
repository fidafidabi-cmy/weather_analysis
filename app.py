from flask import Flask,render_template,request,redirect,url_for
app=Flask (__name__)

import sqlite3


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login",methods=['GET','POST'])
def login():
    if request.method =="POST":
        email = request.form['email']
        password = request.form['pas']
        con =sqlite3.connect("demo.db")
        cur = con.cursor()
        cur.execute("select * from users where email=? and password=?",(email,password))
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
        con=sqlite3.connect("demo.db")
        curs=con.cursor()
        curs.execute("insert into users(email,password) values(?,?)",(email,password))

        con.commit()
        con.close()
        return redirect(url_for("login"))
    return render_template("signup.html")


if __name__=="__main__":
    app.run(debug=True)