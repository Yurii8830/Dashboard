from flask import Flask, render_template

# Ініціалізація Flask
app = Flask(__name__)

# --- Ваші дані ---
# Я переніс усі ваші дані з React у Python
# (Тут я скоротив їх для прикладу, але в коді нижче вони повні)

class_performance = [
    { "subject": 'Математика', "avg": 8.5, "prev": 8.2 },
    { "subject": 'Українська', "avg": 9.1, "prev": 8.9 },
    { "subject": 'Англійська', "avg": 8.8, "prev": 8.7 },
    { "subject": 'Фізика', "avg": 7.9, "prev": 8.1 },
    { "subject": 'Хімія', "avg": 8.3, "prev": 8.0 },
    { "subject": 'Історія', "avg": 8.6, "prev": 8.4 },
]

performance_trend = [
    { "month": 'Вер', "avg": 8.2, "attendance": 94, "homework": 87, "motivation": 78 },
    { "month": 'Жов', "avg": 8.4, "attendance": 95, "homework": 89, "motivation": 82 },
    { "month": 'Лис', "avg": 8.6, "attendance": 93, "homework": 91, "motivation": 85 },
    { "month": 'Груд', "avg": 8.5, "attendance": 94, "homework": 88, "motivation": 83 },
]

grades_distribution = [
    { "grade": '10-12', "count": 45, "color": '#10b981', "percentage": 52 },
    { "grade": '7-9', "count": 32, "color": '#3b82f6', "percentage": 37 },
    { "grade": '4-6', "count": 8, "color": '#f59e0b', "percentage": 9 },
    { "grade": '1-3', "count": 2, "color": '#ef4444', "percentage": 2 },
]

students_at_risk = [
    { "id": 1, "name": 'Іванов Петро', "subject": 'Математика', "grade": 5.2, "trend": 'down', "attendance": 78, "homework": 65, "lastActivity": '2 дні тому', "reason": 'Пропуски занять' },
    { "id": 2, "name": 'Коваленко Марія', "subject": 'Фізика', "grade": 6.1, "trend": 'down', "attendance": 82, "homework": 71, "lastActivity": '1 день тому', "reason": 'Не здає домашні' },
    { "id": 3, "name": 'Сидоренко Олег', "subject": 'Хімія', "grade": 5.8, "trend": 'stable', "attendance": 85, "homework": 68, "lastActivity": '3 дні тому', "reason": 'Низька мотивація' },
]

top_students = [
    { "id": 1, "name": 'Петренко Анна', "avg": 11.2, "subjects": 6, "streak": 15, "improvement": 12, "avatar": '👩', "career": 'IT' },
    { "id": 2, "name": 'Шевченко Іван', "avg": 10.8, "subjects": 6, "streak": 12, "improvement": 8, "avatar": '👨', "career": 'Медицина' },
    { "id": 3, "name": 'Мельник Софія', "avg": 10.5, "subjects": 6, "streak": 10, "improvement": 15, "avatar": '👧', "career": 'Інженерія' },
    { "id": 4, "name": 'Бойко Олександр', "avg": 10.3, "subjects": 6, "streak": 8, "improvement": 10, "avatar": '👦', "career": 'Бізнес' },
]

career_interests = [
    { "career": 'IT & Технології', "students": 8, "percentage": 29, "color": '#3b82f6', "icon": '💻' },
    { "career": 'Медицина', "students": 5, "percentage": 18, "color": '#ef4444', "icon": '🏥' },
    { "career": 'Інженерія', "students": 6, "percentage": 21, "color": '#f59e0b', "icon": '⚙️' },
    { "career": 'Бізнес', "students": 4, "percentage": 14, "color": '#10b981', "icon": '💼' },
    { "career": 'Творчість', "students": 3, "percentage": 11, "color": '#a855f7', "icon": '🎨' },
    { "career": 'Не визначились', "students": 2, "percentage": 7, "color": '#6b7280', "icon": '❓' },
]

skills_radar = [
    { "skill": 'Аналітика', "value": 85 },
    { "skill": 'Креативність', "value": 78 },
    { "skill": 'Комунікація', "value": 92 },
    { "skill": 'Критичне мислення', "value": 88 },
    { "skill": 'Співпраця', "value": 90 },
    { "skill": 'Лідерство', "value": 82 },
]

psychological_metrics = [
    { "metric": 'Мотивація', "value": 83, "change": 5, "color": 'from-purple-500 to-purple-600' },
    { "metric": 'Стресостійкість', "value": 76, "change": -3, "color": 'from-blue-500 to-blue-600' },
    { "metric": 'Командна робота', "value": 88, "change": 7, "color": 'from-green-500 to-green-600' },
    { "metric": 'Самоорганізація', "value": 79, "change": 4, "color": 'from-orange-500 to-orange-600' },
]

recent_activities = [
    { "type": 'test', "student": 'Петренко Анна', "action": 'здала контрольну', "subject": 'Математика', "grade": 12, "time": '15 хв тому', "emoji": '✅' },
    { "type": 'homework', "student": 'Шевченко Іван', "action": 'здав домашнє завдання', "subject": 'Фізика', "grade": 11, "time": '1 год тому', "emoji": '📝' },
    { "type": 'achievement', "student": 'Мельник Софія', "action": 'отримала досягнення', "subject": 'Англійська', "badge": '10 підряд', "time": '2 год тому', "emoji": '🏆' },
    { "type": 'absence', "student": 'Іванов Петро', "action": 'пропустив урок', "subject": 'Хімія', "time": '3 год тому', "emoji": '⚠️' },
    { "type": 'question', "student": 'Коваленко Марія', "action": 'задала питання', "subject": 'Історія', "time": '4 год тому', "emoji": '❓' },
]

upcoming_events = [
    { "type": 'test', "title": 'Контрольна з математики', "date": '8 листопада', "time": '10:00', "class": '10-А', "students": 28, "priority": 'high' },
    { "type": 'meeting', "title": 'Батьківські збори', "date": '10 листопада', "time": '18:00', "class": '10-А', "students": 28, "priority": 'medium' },
    { "type": 'deadline', "title": 'Проект з фізики', "date": '12 листопада', "time": '23:59', "class": '10-А', "students": 28, "priority": 'high' },
    { "type": 'excursion', "title": 'Екскурсія в музей', "date": '15 листопада', "time": '09:00', "class": '10-А', "students": 28, "priority": 'low' },
]

recommendations = [
    { "student": 'Іванов Петро', "action": 'Індивідуальна консультація', "reason": 'Відставання з математики', "priority": 'Високий' },
    { "student": 'Коваленко Марія', "action": 'Додаткові завдання', "reason": 'Готовність до складніших задач', "priority": 'Середній' },
    { "student": '10-А клас', "action": 'Групове обговорення', "reason": 'Підготовка до контрольної', "priority": 'Високий' },
]

# --- Головний маршрут ---
@app.route('/')
def index():
    # Передаємо всі дані у шаблон
    return render_template(
        'index.html',
        class_performance=class_performance,
        performance_trend=performance_trend,
        grades_distribution=grades_distribution,
        students_at_risk=students_at_risk,
        top_students=top_students,
        career_interests=career_interests,
        skills_radar=skills_radar,
        psychological_metrics=psychological_metrics,
        recent_activities=recent_activities,
        upcoming_events=upcoming_events,
        recommendations=recommendations,
        notifications_count=3 # Приклад
    )

# --- Запуск сервера ---
if __name__ == '__main__':
    app.run(debug=True)