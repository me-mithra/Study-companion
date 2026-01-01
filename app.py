from flask import Flask, render_template, request, redirect, url_for, jsonify
from models import db, StudyMaterial, ScheduleItem, StudySession, Quote, Achievement
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key_here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///study_companion.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    materials = StudyMaterial.query.order_by(StudyMaterial.created_at.desc()).all()
    return render_template('home.html', materials=materials)

@app.route('/schedule')
def schedule():
    items = ScheduleItem.query.order_by(ScheduleItem.scheduled_time.asc()).all()
    return render_template('schedule.html', items=items)

@app.route('/about')
def about():
    sessions = StudySession.query.order_by(StudySession.session_date.desc()).all()
    achievements = Achievement.query.all()
    
    # Calculate total time
    total_minutes = sum(s.duration_minutes for s in sessions)
    total_hours = round(total_minutes / 60, 1)
    
    return render_template('about.html', sessions=sessions, achievements=achievements, total_hours=total_hours)

@app.route('/relaxation')
def relaxation():
    quotes = Quote.query.all()
    return render_template('relaxation.html', quotes=quotes)

# API Routes for adding data (basic implementation)
@app.route('/add_material', methods=['POST'])
def add_material():
    title = request.form.get('title')
    m_type = request.form.get('type')
    content = request.form.get('content')
    
    if title and m_type and content:
        new_material = StudyMaterial(title=title, material_type=m_type, content_url=content)
        db.session.add(new_material)
        db.session.commit()
    return redirect(url_for('home'))

@app.route('/log_session', methods=['POST'])
def log_session():
    data = request.get_json()
    if data:
        new_session = StudySession(
            subject=data.get('subject', 'General'),
            duration_minutes=data.get('duration', 0)
        )
        db.session.add(new_session)
        db.session.commit()
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error'}), 400

if __name__ == '__main__':
    app.run(debug=True)
