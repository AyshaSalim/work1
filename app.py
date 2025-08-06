from flask import Flask, render_template, request, redirect, session, url_for
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Upload folder setup
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'mp4'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def splash():
    return render_template('splash.html')

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/home', methods=['POST'])
def home_redirect():
    parent_name = request.form.get('parent_name')
    child_name = request.form.get('child_name')
    support_type = request.form.get('support_type')
    visual_subtype = request.form.get('visual_subtype')

    session['child_name'] = child_name

    if support_type == "visual":
        if visual_subtype == "blind":
            return redirect('/start')
        elif visual_subtype == "color_blind":
            return redirect('/color_detect')
    elif support_type == "autistic":
        return redirect('/autistic_support')

    return "Feature for this support type is under development."

@app.route('/start')
def start():
    child_name = session.get('child_name', 'buddy')
    return render_template('start.html', child_name=child_name)


@app.route('/autistic_support')
def autistic_support():
    return render_template('autistic_support.html')

@app.route('/color_detect')
def color_detect():
    return render_template('color_detect.html')

if __name__ == '__main__':
    app.run(debug=True)