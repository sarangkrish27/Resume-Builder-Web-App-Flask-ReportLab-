from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import generate

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'GET':
        return render_template("index.html")
    else:
        #Personal data
        uname = request.form.get('uname')
        phone = request.form.get('phone')
        email = request.form.get('email')
        hname = request.form.get('hname')
        city = request.form.get('city')
        state = request.form.get('state')
        desc = request.form.get('desc')

        #Experience data

        companies = request.form.getlist('company[]')
        job_titles = request.form.getlist('jtitle[]')
        locations = request.form.getlist('location[]')
        start_dates = request.form.getlist('jstart[]')
        end_dates = request.form.getlist('jend[]')

        #Education data

        school = request.form.getlist('school[]')
        degree = request.form.getlist('degree[]')
        slocation = request.form.getlist('slocation[]')
        sstart_date = request.form.getlist('sstart[]')
        send_date = request.form.getlist('send[]')
        
        # Skills data
        skill_names = request.form.getlist('skill_name[]')
        skill_levels = request.form.getlist('skill_level[]')
        
        # Languages data
        language_names = request.form.getlist('language_name[]')
        language_proficiencies = request.form.getlist('language_proficiency[]')
        
        # Process experiences
        experiences = []
        for i in range(len(companies)):
            experiences.append({
                'company': companies[i],
                'job_title': job_titles[i],
                'location': locations[i],
                'start_date': start_dates[i],
                'end_date': end_dates[i]
            })

        # Process educations
        education=[]
        for i in range(len(school)):
            education.append({
                'school': school[i],
                'degree': degree[i],
                'slocation': slocation[i],
                'sstart_date': sstart_date[i],
                'send_date': send_date[i]
            })
        
        # Process skills
        skills = []
        for i in range(len(skill_names)):
            skills.append({
                'name': skill_names[i],
                'level': skill_levels[i]
            })
        
        # Process languages
        languages = []
        for i in range(len(language_names)):
            languages.append({
                'name': language_names[i],
                'proficiency': language_proficiencies[i]
            })
        
        output = generate.create_resume(uname=uname, phone=phone, email=email, hname=hname, city=city, state=state, desc=desc, experiences=experiences, education=education, skills=skills, languages=languages)

        if output == 0:
            return redirect(url_for('download'))
        else:
            return "ERROR"


@app.route('/download')
def download():
    return render_template('download.html')

@app.route('/download/resume')
def download_resume():
    return send_from_directory(
        'temp_resume',
        'resume.pdf',
        as_attachment=True
    )

if __name__ == '__main__':
    app.run(debug=True, port=8000)