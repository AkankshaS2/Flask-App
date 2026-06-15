from flask import Flask,render_template,jsonify,request
# from flask_sqlalchemy import SQLAlchemy
from datetime import date,datetime
app=Flask(__name__)

# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'

# db = SQLAlchemy(app)

# class User(db.Model):

#     id = db.Column(db.Integer, primary_key=True)

#     name = db.Column(db.String(100), nullable=False)

#     email = db.Column(db.String(100), nullable=False)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit',methods=['POST'])
def form():
    # return render_template('form.html')
    name=request.form.get('name')
    email=request.form.get('email')
    dob_str=request.form.get('dob')

    if not name or not email or not dob_str:
        return "Error: All fields are required"
    
    

    # new_user = User(name=name, email=email)

    # # Add to DB
    # db.session.add(new_user)

    # # Save Changes
    # db.session.commit()
    
    dob=datetime.strptime(dob_str,"%Y-%m-%d")

    today=date.today()
    age=today.year-dob.year
    if today.month<dob.month:
        age-=1
    return render_template('success.html',name=name,email=email,age=age)

@app.route('/rest',methods=['GET'])
def restapi():
    user={
        "name":"Alice",
        "age":18,
    }
    
    return jsonify(user)

if(__name__=="__main__"):
    # with app.app_context():
        # db.create_all()
    app.run(debug=True);