from flask import Flask,render_template,request
import pickle

import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model.pkl")

model = pickle.load(open('model.pkl','rb'))
app=Flask(__name__)
@app.route('/',methods=['GET','POST'])
def index():
    if request.method == 'GET':
        return render_template("index.html")
    elif request.method == 'POST':
        v1=int(request.form['inp1'])
        v2=int(request.form['inp2'])
        v3=int(request.form['inp3'])
        v4=request.form['inp4']
    if v4=="east":
        v4=0
    elif v4=="north":
        v4=1
    elif v4=="south":
        v4=2
    else:
        v4=3
    v5 = request.form['inp5']
    if v5=="California":
        v5=0
    elif v5=="England":
        v5=1
    elif v5=="Florida":
        v5=2
    elif v5=="Gujarat":
        v5=3
    elif v5=="Karnataka":
        v5=4
    elif v5=="Maharashtra":
        v5=5
    elif v5=="Scotland":
        v5=6
    elif v5=="Texas":
        v5=7
    else:
        v5=8
    v6 = request.form['inp6']
    if v6=="India":
        v6=0
    elif v6=="UK":
        v6=1
    else:v6=2
    v7 = request.form['inp7']
    if v7=="Ahmedabad":
        v7=0
    elif v7=="Bangalore":
        v7=1
    elif v7=="Cardiff":
        v7=2
    elif v7=="Edinburgh":
        v7=3
    elif v7=="Houston":
        v7=4
    elif v7=="London":
        v7=5
    elif v7=="Los Angeles":
        v7=6
    elif v7=="Miamie":
        v7=7
    elif v7=="Mumbai":
        v7=8
    else:
        v7=9
    v8 = request.form['inp8']
    if v8=="Apple":
        v8=0
    elif v8=="OnePlus":
        v8=1
    elif v8=="Oppo":
        v8=2
    elif v8=="Samsung":
        v8=3
    elif v8=="Vivo":
        v8=4
    else:
        v8=5
    v9 = request.form['inp9']
    if v9=="Model A":
        v9=0
    elif v9=="Model B":
        v9=1
    elif v9=="Model C":
        v9=2
    else:
        v9=3
    v10=int(request.form['inp10'])

    result=model.predict([[v1,v2,v3,v4,v5,v6,v7,v8,v9,v10]])
    return render_template("result.html",res=result[0])

# app.run(debug=True)














