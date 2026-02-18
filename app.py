# Import the  flask framework
from flask import *


# Below we create a web server based application
app = Flask(__name__)

# below we create the home route
# Routing: This is mapping/connecting different resources to different functions  . We do this by the help  of a decorator.
@app.route("/api/home")
def home(): 
    return jsonify({"message" : "Home Route accessed"})


# below is the products route
@app.route("/api/products")
def products():
    return jsonify({"message" : "Welcome to the product route"})



#below is a route for addition
@app.route("/api/calc", methods =["POST"])
def calculator():
    if request.method == "POST":
        number1 = request.form["number1"]
        number2 = request.form["number2"]
        sum = int(number1) + int(number2)
        return jsonify({"The answer is ": sum})
    

# create a route that is able to calculate the simple interest given the pricipal as 20000, rate as 7% and time as 8 years.
@app.route("/api/inter", methods =["POST"])
def interest():
    if request.method == "POST":
        num1 = request.form["num1"]
        num2 = request.form["num2"]
        num3 = request.form["num3"]
        simple  = int(num1) * int(num2) * int(num3) /100
        return jsonify({"The answer is ": simple})

    



# below we run the application
app.run(debug=True)

