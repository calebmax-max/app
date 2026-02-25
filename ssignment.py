# Import flask and its components
from flask import *
import os
# imort pymysql for connection between the pythonn flask and the database
import pymysql

# create a flask application and give it a name
app = Flask(__name__)

# configure the location where your images will be saved on your application
app.config["UPLOAD_FOLDER"] = "static/images"
 # below is the route for adding smartphones
@app.route("/api/add_smartphone", methods = ["POST"])
def addsmartphones():
    if request.method =="POST":
     name = request.form["name"]
     brand = request.form["brand"]
     model = request.form["model"]
     storage = request.form["storage"]
     ram = request.form["ram"]
     battery = request.form["battery"]
     price =request.form["price"]
     stock = request.form["stock"]
     photo = request.files["photo"]

     filename = photo.filename
     photo_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)

     photo.save(photo_path)

     connection = pymysql.connect(host="localhost", user= "root", password="", database="online")

     cursor = connection.cursor()
     sql = "INSERT INTO smartphones(name,brand,model,storage,ram,battery,price,stock,photo) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)"

     # create a tuple  that will hold the data from the form which are currently held from the different variables declared
     data = (name,brand,model,storage,ram,battery,price,stock,filename)

     cursor.execute(sql,data)

     connection.commit()

    

     return jsonify({"message" : "Item added successfully"})
    


# below is the route foe adding laptops
@app.route("/api/add_laptop", methods = ["POST"] )
def addlaptop():
   if request.method == "POST":
    name = request.form["name"]
    brand = request.form["brand"]
    processor = request.form["processor"]
    ram = request.form["ram"]
    storage = request.form["storage"]
    screensize = request.form["screensize"]
    price = request.form["price"]
    stock = request.form["stock"]
    photo = request.files["photo"]

    filename = photo.filename
    photo_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    photo.save(photo_path)

    connection = pymysql.connect(host="localhost", user="root", password="",database="online" )

    cursor = connection.cursor()
    sql = "INSERT INTO laptops(name,brand,processor,ram,storage,screensize,price,stock,photo) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)"

    data = (name,brand,processor,ram,storage,screensize,price,stock,filename)

    cursor.execute(sql,data)
    connection.commit()
      











    return jsonify ({"message" : "Item added successfully"})


# Run the application
app.run(debug=True)
