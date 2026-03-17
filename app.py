from flask import Flask, render_template, request, send_file
import openai
import pdfkit
import os
import qrcode
from io import BytesIO

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'
# 🔹 Enter your OpenAI API key here
openai.api_key = "AIzaSyBLQjsboJJPGG1fbHGhND09E4bm8fdb6dE"
import openai
import pdfkit
import os
import qrcode
from io import BytesIO

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# 🔹 Enter your OpenAI API key here
openai.api_key = "AIzaSyBLQjsboJJPGG1fbHGhND09E4bm8fdb6dE"
import openai
import pdfkit
import os
import qrcode
from io import BytesIO

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# 🔹 Enter your OpenAI API key here
openai.api_key = "AIzaSyBLQjsboJJPGG1fbHGhND09E4bm8fdb6dE"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/resume', methods=['GET', 'POST'])
def resume():
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        email = request.form.get('email')
        objective = request.form.get('objective')
        education = request.form.get('education')
        skills = request.form.get('skills')
        experience = request.form.get('experience')
        certification = request.form.get('certification')
        language = request.form.get('language')
        hobbies = request.form.get('hobbies')

        # Photo Upload
        photo_file = request.files.get('photo')
        photo_path = ""
        if photo_file:
            photo_path = os.path.join(app.config['UPLOAD_FOLDER'], photo_file.filename)
            photo_file.save(photo_path)

        # AI Resume Suggestion
        ai_response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role":"user",
                       "content":f"Generate a professional resume summary for {name} with skills {skills} and experience {experience}"}]
        )
        ai_text = ai_response.choices[0].message.content

        # QR Code
        qr = qrcode.QRCode(box_size=2)
        qr.add_data(f"{name} | {email}")
        qr.make(fit=True)
        qr_img = qr.make_image(fill_color="black", back_color="white")
        qr_bytes = BytesIO()
        qr_img.save(qr_bytes)
        qr_bytes.seek(0)
        qr_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{name}_qr.png")
        with open(qr_path, 'wb') as f:
            f.write(qr_bytes.read())

        # Generate HTML Resume
        html_resume = f"""
        <h1>{name}</h1>
        <p>{phone} | {email}</p>
        <img src="{photo_path}" style="width:120px;height:140px;float:right;margin:10px">
        <h3>Career Objective</h3><p>{objective}</p>
        <h3>Education</h3><p>{education}</p>
        <h3>Skills</h3><p>{skills}</p>
        <h3>Experience</h3><p>{experience}</p>
        <h3>Certifications</h3><p>{certification}</p>
        <h3>Languages</h3><p>{language}</p>
        <h3>Hobbies</h3><p>{hobbies}</p>
        <h3>AI Suggested Summary</h3><p>{ai_text}</p>
        <img src="{qr_path}">
        """

        # PDF Path
        pdf_path = os.path.join("static", f"{name}_resume.pdf")
        pdfkit.from_string(html_resume, pdf_path)

        return send_file(pdf_path, as_attachment=True)

    return render_template('resume.html')

if __name__ == "__main__":
    
    app.run(debug=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/resume', methods=['GET', 'POST'])
def resume():
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        email = request.form.get('email')
        objective = request.form.get('objective')
        education = request.form.get('education')
        skills = request.form.get('skills')
        experience = request.form.get('experience')
        certification = request.form.get('certification')
        language = request.form.get('language')
        hobbies = request.form.get('hobbies')

        # Photo Upload
        photo_file = request.files.get('photo')
        photo_path = ""
        if photo_file:
            photo_path = os.path.join(app.config['UPLOAD_FOLDER'], photo_file.filename)
            photo_file.save(photo_path)

        # AI Resume Suggestion
        ai_response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role":"user",
                       "content":f"Generate a professional resume summary for {name} with skills {skills} and experience {experience}"}]
        )
        ai_text = ai_response.choices[0].message.content

        # QR Code
        qr = qrcode.QRCode(box_size=2)
        qr.add_data(f"{name} | {email}")
        qr.make(fit=True)
        qr_img = qr.make_image(fill_color="black", back_color="white")
        qr_bytes = BytesIO()
        qr_img.save(qr_bytes)
        qr_bytes.seek(0)
        qr_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{name}_qr.png")
        with open(qr_path, 'wb') as f:
            f.write(qr_bytes.read())

        # Generate HTML Resume
        html_resume = f"""
        <h1>{name}</h1>
        <p>{phone} | {email}</p>
        <img src="{photo_path}" style="width:120px;height:140px;float:right;margin:10px">
        <h3>Career Objective</h3><p>{objective}</p>
        <h3>Education</h3><p>{education}</p>
        <h3>Skills</h3><p>{skills}</p>
        <h3>Experience</h3><p>{experience}</p>
        <h3>Certifications</h3><p>{certification}</p>
        <h3>Languages</h3><p>{language}</p>
        <h3>Hobbies</h3><p>{hobbies}</p>
        <h3>AI Suggested Summary</h3><p>{ai_text}</p>
        <img src="{qr_path}">
        """

        # PDF Path
        pdf_path = os.path.join("static", f"{name}_resume.pdf")
        pdfkit.from_string(html_resume, pdf_path)

        return send_file(pdf_path, as_attachment=True)

    return render_template('resume.html')

if __name__ == "__main__":
    app.run(debug=True)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/resume', methods=['GET', 'POST'])
def resume():
    if request.method == 'POST':
        name = request.form.get('name')
        phone = request.form.get('phone')
        email = request.form.get('email')
        objective = request.form.get('objective')
        education = request.form.get('education')
        skills = request.form.get('skills')
        experience = request.form.get('experience')
        certification = request.form.get('certification')
        language = request.form.get('language')
        hobbies = request.form.get('hobbies')

        # Photo Upload
        photo_file = request.files.get('photo')
        photo_path = ""
        if photo_file:
            photo_path = os.path.join(app.config['UPLOAD_FOLDER'], photo_file.filename)
            photo_file.save(photo_path)

        # AI Resume Suggestion
        ai_response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role":"user",
                       "content":f"Generate a professional resume summary for {name} with skills {skills} and experience {experience}"}]
        )
        ai_text = ai_response.choices[0].message.content

        # QR Code
        qr = qrcode.QRCode(box_size=2)
        qr.add_data(f"{name} | {email}")
        qr.make(fit=True)
        qr_img = qr.make_image(fill_color="black", back_color="white")
        qr_bytes = BytesIO()
        qr_img.save(qr_bytes)
        qr_bytes.seek(0)
        qr_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{name}_qr.png")
        with open(qr_path, 'wb') as f:
            f.write(qr_bytes.read())

        # Generate HTML Resume
        html_resume = f"""
        <h1>{name}</h1>
        <p>{phone} | {email}</p>
        <img src="{photo_path}" style="width:120px;height:140px;float:right;margin:10px">
        <h3>Career Objective</h3><p>{objective}</p>
        <h3>Education</h3><p>{education}</p>
        <h3>Skills</h3><p>{skills}</p>
        <h3>Experience</h3><p>{experience}</p>
        <h3>Certifications</h3><p>{certification}</p>
        <h3>Languages</h3><p>{language}</p>
        <h3>Hobbies</h3><p>{hobbies}</p>
        <h3>AI Suggested Summary</h3><p>{ai_text}</p>
        <img src="{qr_path}">
        """

        # PDF Path
        pdf_path = os.path.join("static", f"{name}_resume.pdf")
        pdfkit.from_string(html_resume, pdf_path)

        return send_file(pdf_path, as_attachment=True)

    return render_template('resume.html')

if __name__ == "__main__":
    app.run(debug=True)