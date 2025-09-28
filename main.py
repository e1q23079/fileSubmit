from flask import Flask,request,render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/putData',methods=['POST'])
def putData():
    data = request.files.get('FILE')
    data.save(f'./file/{data.filename}')
    return render_template('result.html')

if __name__ =='__main__':
    app.debug = True
    app.run(host="0.0.0.0",port=5000)