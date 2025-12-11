#end point /login-->login form
#/dashboard
from flask import Flask, request,render_template
app=Flask(__name__)

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='GET':
        return render_template('login_form.html')
    if request.method=='POST':
        name=request.form["name"]
        password=request.form["password"]
        if name=="MAD1" and password=="flask123":
            return f"hello{name},welcome to MAD1"
        elif name!="MAD1" and password=="flask123":
            return "<h1>INVALID name</h1>"
        elif name=="MAD1" and password!="flask123":
            return "<h1>INVALID PASSWORD</h1>"
        elif name!="MAD1" and password!="flask123":
            return "<h1>INVALID DATA</h1>"
app.run(debug=True)

