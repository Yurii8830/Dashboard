from flask import Flask, render_template, jsonify, request, send_file
from datetime import datetime, timedelta
import random, math, io
import pandas as pd

app = Flask(__name__)

# -------------------------
# РОЗШИРЕНИЙ НАБІР СТУДЕНТІВ (20 осіб)
# -------------------------
students = [
    {"id": 1, "name": "Анна Петренко", "avg": 11.4, "motivation": 92, "attendance": 98, "homework": 97, "interests": ["IT","Мови"], "avatar": "👩"},
    {"id": 2, "name": "Іван Шевченко", "avg": 10.8, "motivation": 88, "attendance": 95, "homework": 94, "interests": ["Фізика","Математика"], "avatar": "👨"},
    {"id": 3, "name": "Софія Мельник", "avg": 10.6, "motivation": 90, "attendance": 97, "homework": 95, "interests": ["Медицина","Біологія"], "avatar": "👧"},
    {"id": 4, "name": "Олександр Бойко", "avg": 10.3, "motivation": 84, "attendance": 92, "homework": 91, "interests": ["Інженерія","Робототехніка"], "avatar": "👦"},
    {"id": 5, "name": "Марія Коваленко", "avg": 9.9, "motivation": 81, "attendance": 90, "homework": 88, "interests": ["Бізнес","Економіка"], "avatar": "👩‍💼"},
    {"id": 6, "name": "Петро Іванов", "avg": 8.7, "motivation": 70, "attendance": 85, "homework": 78, "interests": ["Хімія","Біологія"], "avatar": "🧑‍🔬"},
    {"id": 7, "name": "Олег Сидоренко", "avg": 7.6, "motivation": 66, "attendance": 78, "homework": 70, "interests": ["Творчість","Дизайн"], "avatar": "🎨"},
    {"id": 8, "name": "Катерина Лис", "avg": 9.2, "motivation": 83, "attendance": 93, "homework": 90, "interests": ["Психологія","Суспільство"], "avatar": "👩‍🎓"},
    {"id": 9, "name": "Дмитро Савчук", "avg": 8.9, "motivation": 76, "attendance": 87, "homework": 82, "interests": ["Механіка","Інженерія"], "avatar": "⚙️"},
    {"id": 10, "name": "Тетяна Білик", "avg": 11.0, "motivation": 95, "attendance": 99, "homework": 100, "interests": ["Медицина","Волонтерство"], "avatar": "🧑‍⚕️"},
    {"id": 11, "name": "Микита Орлик", "avg": 7.1, "motivation": 60, "attendance": 72, "homework": 60, "interests": ["Спорт","Технології"], "avatar": "🏃‍♂️"},
    {"id": 12, "name": "Вікторія Гнатюк", "avg": 9.5, "motivation": 84, "attendance": 94, "homework": 92, "interests": ["IT","Дизайн"], "avatar": "👩‍💻"},
    {"id": 13, "name": "Роман Кравчук", "avg": 6.8, "motivation": 55, "attendance": 68, "homework": 58, "interests": ["Техніка"], "avatar": "👨‍🔧"},
    {"id": 14, "name": "Наталія Соколовська", "avg": 8.2, "motivation": 75, "attendance": 86, "homework": 80, "interests": ["Мови","Історія"], "avatar": "👩‍🏫"},
    {"id": 15, "name": "Ярослав Петров", "avg": 9.0, "motivation": 79, "attendance": 88, "homework": 85, "interests": ["ІТ","Гри"], "avatar": "🕹️"},
    {"id": 16, "name": "Олена Дуб", "avg": 10.1, "motivation": 87, "attendance": 96, "homework": 93, "interests": ["Медицина","Хімія"], "avatar": "🧑‍⚕️"},
    {"id": 17, "name": "Ганна Мироненко", "avg": 7.9, "motivation": 69, "attendance": 80, "homework": 74, "interests": ["Мистецтво"], "avatar": "🎭"},
    {"id": 18, "name": "Артем Кот", "avg": 8.4, "motivation": 73, "attendance": 84, "homework": 79, "interests": ["Робототехніка","Механіка"], "avatar": "🤖"},
    {"id": 19, "name": "Оксана Буряк", "avg": 9.7, "motivation": 85, "attendance": 92, "homework": 90, "interests": ["Бізнес","Право"], "avatar": "👩‍⚖️"},
    {"id": 20, "name": "Ігор Левченко", "avg": 6.0, "motivation": 50, "attendance": 65, "homework": 55, "interests": ["Техніка","Спорт"], "avatar": "🏋️‍♂️"},
]

# -------------------------
# ПРЕДМЕТИ, ТРЕНДИ, РОЗПОДІЛИ
# -------------------------
subjects = ["Математика", "Фізика", "Англійська", "Історія", "Біологія", "Хімія"]
class_performance = [{"subject": s, "avg": round(random.uniform(7.2, 11.6),1), "prev": round(random.uniform(7.0, 11.4),1)} for s in subjects]

performance_trend = [
    {"month": m, "avg": round(random.uniform(7.0, 11.5),1), "motivation": round(random.uniform(60,95),1)}
    for m in ["Вер", "Жов", "Лис", "Груд", "Січ", "Лют", "Бер"]
]

grades_distribution = [
    {"grade": "10-12", "count": 42, "color": "#10b981", "percentage": 48},
    {"grade": "7-9", "count": 50, "color": "#3b82f6", "percentage": 40},
    {"grade": "4-6", "count": 15, "color": "#f59e0b", "percentage": 10},
    {"grade": "1-3", "count": 3, "color": "#ef4444", "percentage": 2},
]

# -------------------------
# ПОДІЇ ТА ЗАВДАННЯ
# -------------------------
upcoming_events = [
    {"id": 1, "title": "Контрольна з математики", "date": (datetime.now()+timedelta(days=2)).strftime("%d.%m.%Y"), "time": "10:00", "class": "10-А", "priority": "high"},
    {"id": 2, "title": "Практикум з хімії", "date": (datetime.now()+timedelta(days=5)).strftime("%d.%m.%Y"), "time": "12:00", "class": "10-А", "priority": "medium"},
    {"id": 3, "title": "Батьківські збори", "date": (datetime.now()+timedelta(days=7)).strftime("%d.%m.%Y"), "time": "18:00", "class": "10-А", "priority": "medium"},
    {"id": 4, "title": "Екскурсія в лабораторію", "date": (datetime.now()+timedelta(days=10)).strftime("%d.%m.%Y"), "time": "09:00", "class": "10-А", "priority": "low"},
]

tasks = [
    {"id": 1, "title": "Проект з фізики (групи A,B)", "deadline": (datetime.now()+timedelta(days=3)).strftime("%d.%m.%Y"), "status": "active", "progress": 45},
    {"id": 2, "title": "Есе з історії", "deadline": (datetime.now()+timedelta(days=6)).strftime("%d.%m.%Y"), "status": "pending", "progress": 10},
    {"id": 3, "title": "Проект з біології", "deadline": (datetime.now()+timedelta(days=9)).strftime("%d.%m.%Y"), "status": "active", "progress": 30},
    {"id": 4, "title": "Підготовка до олімпіади", "deadline": (datetime.now()+timedelta(days=14)).strftime("%d.%m.%Y"), "status": "planned", "progress": 5},
]

# -------------------------
# РЕКОМЕНДАЦІЇ, ПОРАДИ, ПОМІЧНИК
# -------------------------
def recommend_for_student(s):
    recs = []
    if s["avg"] < 7:
        recs.append("Індивідуальні заняття з вчителем.")
        recs.append("Домашні базових завдань — 2 рази на тиждень.")
    if s["attendance"] < 80:
        recs.append("Підвищити відвідуваність — повідомити батьків.")
    if s["motivation"] < 70:
        recs.append("Менторинг та короткі мотиваційні сесії.")
    if not recs:
        recs.append("Підтримувати поточний темп, запропонувати поглиблені завдання.")
    return recs

# Проста модель прогнозу кар'єри (ключові інтереси -> оцінки)
career_keywords = {
    "IT & Технології": ["it","програм","інформ","комп'ют","робот","гейм"],
    "Медицина": ["мед","біолог","лікар","здрав","хірург"],
    "Інженерія": ["інжен","техн","механ","електро","робот"],
    "Бізнес": ["бізн","екон","менедж","маркет"],
    "Творчість": ["творч","дизайн","мистецт","музик","драм"],
}

def predict_career(student):
    # базова вірогідність із середнього бала та мотивації
    grade_score = max(0, min(1, (student["avg"] - 1) / 11))
    mot_score = student["motivation"] / 100
    base = 0.5*grade_score + 0.5*mot_score

    scores = {k: 0.05 for k in career_keywords.keys()}
    # інтереси
    for it in student.get("interests", []):
        t = it.lower()
        for k, kws in career_keywords.items():
            for kw in kws:
                if kw in t:
                    scores[k] += 0.35

    # комбінуємо
    for k in list(scores.keys()):
        scores[k] = max(0, base + scores[k] + random.uniform(-0.05, 0.05))

    # softmax -> %
    exps = {k: math.exp(v) for k, v in scores.items()}
    ssum = sum(exps.values())
    probs = {k: round((exps[k]/ssum)*100,1) for k in exps}
    return probs

# -------------------------
# ДОПОМОЖНІ МАРШРУТИ / API
# -------------------------
@app.route('/')
def index():
    now = datetime.now().strftime("%d.%m.%Y %H:%M")
    # додамо прогноз та рекомендації кожному студенту (щоб шаблон мав початкові значення)
    enriched = []
    for s in students:
        s2 = s.copy()
        s2["prediction"] = predict_career(s2)
        s2["recommendations"] = recommend_for_student(s2)
        enriched.append(s2)

    # агрегатні метрики
    avg_class = round(sum(s["avg"] for s in students)/len(students),2)
    avg_motivation = round(sum(s["motivation"] for s in students)/len(students),1)
    avg_attendance = round(sum(s["attendance"] for s in students)/len(students),1)

    return render_template(
        'index.html',
        now=now,
        students=enriched,
        class_performance=class_performance,
        performance_trend=performance_trend,
        grades_distribution=grades_distribution,
        upcoming_events=upcoming_events,
        tasks=tasks,
        avg_class=avg_class,
        avg_motivation=avg_motivation,
        avg_attendance=avg_attendance
    )

# API: повернути студентів (фільтри: q, status)
@app.route('/api/students')
def api_students():
    q = request.args.get('q','').lower()
    status = request.args.get('status','')  # 'top','risk'
    result = []
    for s in students:
        s2 = s.copy()
        s2["prediction"] = predict_career(s2)
        s2["recommendations"] = recommend_for_student(s2)
        if q:
            if q in s2["name"].lower() or any(q in it.lower() for it in s2.get("interests",[])) or q in s2.get("avatar",""):
                pass
            else:
                continue
        if status == 'top' and s2["avg"] < 10:
            continue
        if status == 'risk' and s2["avg"] >= 7:
            continue
        result.append(s2)
    return jsonify(result)

# API: деталі студента
@app.route('/api/student/<int:student_id>')
def api_student(student_id):
    s = next((x for x in students if x["id"]==student_id), None)
    if not s:
        return jsonify({"error":"not found"}), 404
    s2 = s.copy()
    s2["timeline"] = []
    today = datetime.now()
    for i in range(8):
        s2["timeline"].append({"date": (today - timedelta(days=i*7)).strftime("%d.%m.%Y"), "grade": round(max(1, s["avg"] + random.uniform(-1.5,1.5)),1)})
    s2["timeline"].reverse()
    s2["prediction"] = predict_career(s2)
    s2["recommendations"] = recommend_for_student(s2)
    s2["hour_activity"] = [int(5 + 5*math.sin(i/24*2*math.pi) + random.random()*3) for i in range(24)]
    return jsonify(s2)

# API: аналітика
@app.route('/api/analytics')
def api_analytics():
    return jsonify({
        "class_performance": class_performance,
        "performance_trend": performance_trend,
        "grades_distribution": grades_distribution,
        "activity_by_hour": [int(5 + 5*math.sin(i/24*2*math.pi) + random.random()*3) for i in range(24)]
    })

# API: передбачення для всіх
@app.route('/api/predict_all')
def api_predict_all():
    out = []
    for s in students:
        preds = predict_career(s)
        out.append({"id": s["id"], "name": s["name"], "predictions": preds})
    return jsonify(out)

# Export CSV students
@app.route('/export/students.csv')
def export_students_csv():
    df = pd.DataFrame(students)
    buf = io.StringIO()
    df.to_csv(buf, index=False)
    mem = io.BytesIO()
    mem.write(buf.getvalue().encode('utf-8'))
    mem.seek(0)
    return send_file(mem, mimetype='text/csv', as_attachment=True, download_name='students.csv')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5050)
