#!/usr/bin/env python
"""
Django скрипт для заполнения базы данных тестовыми данными.
Запуск: python seed_database.py
"""
import os
import sys
import django
from datetime import datetime, timedelta, date
from decimal import Decimal
import random

# Добавляем путь к проекту
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

# Настройка Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# Импорты Django моделей
from django.contrib.auth.hashers import make_password
from django.db import transaction
from accounts.models import User, Student, DepartmentHead, Parent
from course.models import Program, Course, CourseAllocation, Upload, UploadVideo
from core.models import NewsAndEvents, Session, Semester
from core.utils import unique_slug_generator
from quiz.models import Quiz, Question, MCQuestion, Choice, EssayQuestion, Sitting
from result.models import TakenCourse, Result

def seed_database():
    """Инициализация базы данных тестовыми данными"""
    
    print("=== ЗАПОЛНЕНИЕ БАЗЫ ДАННЫХ ТЕСТОВЫМИ ДАННЫМИ ===")
    
    with transaction.atomic():
        # Очистка существующих данных
        print("Удаление существующих данных...")
        # Удаляем все данные, кроме суперпользователей
        TakenCourse.objects.all().delete()
        Result.objects.all().delete()
        Quiz.objects.all().delete()
        CourseAllocation.objects.all().delete()
        Course.objects.all().delete()
        Program.objects.all().delete()
        Parent.objects.all().delete()
        DepartmentHead.objects.all().delete()
        Student.objects.all().delete()
        User.objects.all().delete()  # Удаляем всех пользователей
        NewsAndEvents.objects.all().delete()
        Session.objects.all().delete()
        Semester.objects.all().delete()
        
        print("Создание сессий и семестров...")
        # 1. СОЗДАНИЕ СЕССИЙ И СЕМЕСТРОВ
        current_session = Session.objects.create(
            session="2024/2025",
            is_current_session=True,
            next_session_begins=date(2025, 9, 1)
        )
        
        current_semester = Semester.objects.create(
            semester="First",
            is_current_semester=True,
            session=current_session,
            next_semester_begins=date(2025, 2, 1)
        )
        
        print("Создание программ обучения...")
        # 2. СОЗДАНИЕ ПРОГРАММ ОБУЧЕНИЯ
        programs_data = [
            {"title": "Компьютерные науки", "summary": "Программа изучения компьютерных наук и программирования"},
            {"title": "Математика", "summary": "Программа изучения высшей математики и прикладных наук"},
            {"title": "Физика", "summary": "Программа изучения физики и естественных наук"},
            {"title": "Информационные технологии", "summary": "Программа изучения IT технологий и веб-разработки"},
            {"title": "Инженерия", "summary": "Программа инженерно-технического направления"}
        ]
        
        programs = []
        for prog_data in programs_data:
            program = Program.objects.create(**prog_data)
            programs.append(program)
        
        print("Создание пользователей...")
        # 3. СОЗДАНИЕ АДМИНИСТРАТОРА
        admin = User.objects.create(
            username='admin',
            email='admin@skylearn.com',
            password=make_password('admin123'),
            first_name='Админ',
            last_name='Системный',
            is_superuser=True,
            is_staff=True
        )
        
        # 4. СОЗДАНИЕ ПРЕПОДАВАТЕЛЕЙ (10 человек)
        teachers = []
        teacher_data = [
            {'username': 'ivanov_ip', 'first': 'Иван', 'last': 'Петров', 'email': 'ivanov@skylearn.com'},
            {'username': 'sidorova_ms', 'first': 'Мария', 'last': 'Сидорова', 'email': 'sidorova@skylearn.com'},
            {'username': 'kozlov_ak', 'first': 'Алексей', 'last': 'Козлов', 'email': 'kozlov@skylearn.com'},
            {'username': 'vasilieva_ev', 'first': 'Елена', 'last': 'Васильева', 'email': 'vasilieva@skylearn.com'},
            {'username': 'nikolaev_dn', 'first': 'Дмитрий', 'last': 'Николаев', 'email': 'nikolaev@skylearn.com'},
            {'username': 'petrova_an', 'first': 'Анна', 'last': 'Петрова', 'email': 'petrova@skylearn.com'},
            {'username': 'sokolov_mv', 'first': 'Михаил', 'last': 'Соколов', 'email': 'sokolov@skylearn.com'},
            {'username': 'fedorova_tv', 'first': 'Татьяна', 'last': 'Федорова', 'email': 'fedorova@skylearn.com'},
            {'username': 'volkov_sv', 'first': 'Сергей', 'last': 'Волков', 'email': 'volkov@skylearn.com'},
            {'username': 'morozova_ok', 'first': 'Ольга', 'last': 'Морозова', 'email': 'morozova@skylearn.com'}
        ]
        
        for data in teacher_data:
            teacher = User.objects.create(
                username=data['username'],
                email=data['email'],
                password=make_password('teacher123'),
                first_name=data['first'],
                last_name=data['last'],
                is_lecturer=True,
                phone=f"+7900{random.randint(1000000, 9999999)}",
                address=f"ул. {random.choice(['Центральная', 'Московская', 'Ленина', 'Пушкина'])}, {random.randint(1, 50)}",
                gender=random.choice(['M', 'F'])
            )
            teachers.append(teacher)
        
        # 5. СОЗДАНИЕ СТУДЕНТОВ (30 человек)
        students = []
        student_names = [
            ('Александр', 'Иванов', 'M'), ('Екатерина', 'Петрова', 'F'), ('Михаил', 'Смирнов', 'M'),
            ('Анна', 'Кузнецова', 'F'), ('Сергей', 'Попов', 'M'), ('Ольга', 'Васильева', 'F'),
            ('Андрей', 'Соколов', 'M'), ('Наталья', 'Михайлова', 'F'), ('Владимир', 'Новиков', 'M'),
            ('Татьяна', 'Федорова', 'F'), ('Николай', 'Морозов', 'M'), ('Ирина', 'Волкова', 'F'),
            ('Павел', 'Алексеев', 'M'), ('Светлана', 'Лебедева', 'F'), ('Денис', 'Семенов', 'M'),
            ('Юлия', 'Егорова', 'F'), ('Максим', 'Павлов', 'M'), ('Марина', 'Козлова', 'F'),
            ('Артем', 'Степанов', 'M'), ('Елена', 'Николаева', 'F'), ('Роман', 'Орлов', 'M'),
            ('Дарья', 'Андреева', 'F'), ('Игорь', 'Макаров', 'M'), ('Виктория', 'Никитина', 'F'),
            ('Алексей', 'Захаров', 'M'), ('Кристина', 'Зайцева', 'F'), ('Дмитрий', 'Соловьев', 'M'),
            ('Анастасия', 'Борисова', 'F'), ('Евгений', 'Яковлев', 'M'), ('Полина', 'Григорьева', 'F')
        ]
        
        for i, (first_name, last_name, gender) in enumerate(student_names):
            username = f"student{i+1:02d}"
            user = User.objects.create(
                username=username,
                email=f"{username}@skylearn.com",
                password=make_password('student123'),
                first_name=first_name,
                last_name=last_name,
                is_student=True,
                phone=f"+7900{random.randint(1000000, 9999999)}",
                address=f"ул. {random.choice(['Студенческая', 'Молодежная', 'Университетская'])}, {random.randint(1, 100)}",
                gender=gender
            )
            
            # Создание профиля студента
            student = Student.objects.create(
                student=user,
                level=random.choice(['Bachelor', 'Master']),
                program=random.choice(programs)
            )
            students.append(student)
        
        print("Создание заведующих кафедрами...")
        # 6. СОЗДАНИЕ ЗАВЕДУЮЩИХ КАФЕДРАМИ
        dept_heads = []
        for i, program in enumerate(programs[:3]):  # Только для первых 3 программ
            dept_head_user = teachers[i]  # Используем первых преподавателей как зав. кафедрами
            dept_head_user.is_dep_head = True
            dept_head_user.save()
            
            dept_head = DepartmentHead.objects.create(
                user=dept_head_user,
                department=program
            )
            dept_heads.append(dept_head)
        
        print("Создание курсов...")
        # 7. СОЗДАНИЕ КУРСОВ
        courses_data = [
            {
                'title': 'Основы программирования на Python',
                'code': 'CS101',
                'credit': 4,
                'summary': 'Изучите основы программирования на Python с нуля',
                'program_idx': 0,
                'level': 'Bachelor',
                'year': 1,
                'semester': 'First'
            },
            {
                'title': 'Веб-разработка с Django',
                'code': 'CS201',
                'credit': 5,
                'summary': 'Создание современных веб-приложений с использованием Django',
                'program_idx': 0,
                'level': 'Bachelor',
                'year': 2,
                'semester': 'First'
            },
            {
                'title': 'Высшая математика',
                'code': 'MATH101',
                'credit': 6,
                'summary': 'Курс высшей математики для технических специальностей',
                'program_idx': 1,
                'level': 'Bachelor',
                'year': 1,
                'semester': 'First'
            },
            {
                'title': 'Линейная алгебра',
                'code': 'MATH102',
                'credit': 4,
                'summary': 'Основы линейной алгебры и векторных пространств',
                'program_idx': 1,
                'level': 'Bachelor',
                'year': 1,
                'semester': 'Second'
            },
            {
                'title': 'Общая физика',
                'code': 'PHYS101',
                'credit': 5,
                'summary': 'Основы классической физики',
                'program_idx': 2,
                'level': 'Bachelor',
                'year': 1,
                'semester': 'First'
            },
            {
                'title': 'Квантовая механика',
                'code': 'PHYS301',
                'credit': 6,
                'summary': 'Введение в квантовую механику',
                'program_idx': 2,
                'level': 'Master',
                'year': 1,
                'semester': 'First'
            },
            {
                'title': 'Базы данных',
                'code': 'IT201',
                'credit': 4,
                'summary': 'Проектирование и управление базами данных',
                'program_idx': 3,
                'level': 'Bachelor',
                'year': 2,
                'semester': 'First'
            },
            {
                'title': 'Сети и интернет',
                'code': 'IT301',
                'credit': 5,
                'summary': 'Принципы работы компьютерных сетей',
                'program_idx': 3,
                'level': 'Bachelor',
                'year': 3,
                'semester': 'First'
            },
            {
                'title': 'Инженерная графика',
                'code': 'ENG101',
                'credit': 3,
                'summary': 'Основы технического черчения',
                'program_idx': 4,
                'level': 'Bachelor',
                'year': 1,
                'semester': 'First'
            },
            {
                'title': 'Материаловедение',
                'code': 'ENG201',
                'credit': 4,
                'summary': 'Свойства и применение инженерных материалов',
                'program_idx': 4,
                'level': 'Bachelor',
                'year': 2,
                'semester': 'First'
            }
        ]
        
        courses = []
        for course_data in courses_data:
            program = programs[course_data.pop('program_idx')]
            course = Course.objects.create(
                program=program,
                **course_data
            )
            # Генерируем slug если он пустой
            if not course.slug:
                course.slug = unique_slug_generator(course)
                course.save()
            courses.append(course)
        
        print("Назначение преподавателей на курсы...")
        # 8. НАЗНАЧЕНИЕ ПРЕПОДАВАТЕЛЕЙ НА КУРСЫ
        for i, course in enumerate(courses):
            teacher = teachers[i % len(teachers)]
            allocation, created = CourseAllocation.objects.get_or_create(
                lecturer=teacher,
                session=current_session
            )
            allocation.courses.add(course)
        
        print("Запись студентов на курсы и создание оценок...")
        # 9. ЗАПИСЬ СТУДЕНТОВ НА КУРСЫ И СОЗДАНИЕ ОЦЕНОК
        for student in students:
            # Каждый студент записан на 2-5 курсов соответствующего уровня
            available_courses = [c for c in courses if c.level == student.level]
            if available_courses:
                max_courses = min(5, len(available_courses))
                num_courses = random.randint(1, max_courses) if max_courses >= 1 else 1
                selected_courses = random.sample(available_courses, min(num_courses, len(available_courses)))
                
                for course in selected_courses:
                    # Создаем оценки по курсу
                    taken_course = TakenCourse.objects.create(
                        student=student,
                        course=course,
                        assignment=Decimal(str(random.randint(15, 25))),  # max 25
                        mid_exam=Decimal(str(random.randint(15, 25))),    # max 25
                        quiz=Decimal(str(random.randint(8, 15))),         # max 15
                        attendance=Decimal(str(random.randint(8, 10))),   # max 10
                        final_exam=Decimal(str(random.randint(20, 35)))   # max 35
                    )
            else:
                # Если нет курсов для уровня студента, записываем на любые курсы
                max_courses = min(4, len(courses))
                num_courses = random.randint(1, max_courses) if max_courses >= 1 else 1
                selected_courses = random.sample(courses, min(num_courses, len(courses)))
                
                for course in selected_courses:
                    # Создаем оценки по курсу
                    taken_course = TakenCourse.objects.create(
                        student=student,
                        course=course,
                        assignment=Decimal(str(random.randint(15, 25))),  # max 25
                        mid_exam=Decimal(str(random.randint(15, 25))),    # max 25
                        quiz=Decimal(str(random.randint(8, 15))),         # max 15
                        attendance=Decimal(str(random.randint(8, 10))),   # max 10
                        final_exam=Decimal(str(random.randint(20, 35)))   # max 35
                    )
        
        print("Создание квизов и вопросов...")
        # 10. СОЗДАНИЕ КВИЗОВ И ВОПРОСОВ
        for course in courses[:5]:  # Добавляем квизы только для первых 5 курсов
            # Создаем квиз для курса
            quiz = Quiz.objects.create(
                course=course,
                title=f'Тест по курсу "{course.title}"',
                description=f'Проверочный тест по материалам курса {course.title}',
                category='practice',
                pass_mark=60,
                random_order=True,
                answers_at_end=True
            )
            
            # Добавляем 5 вопросов к каждому квизу
            questions_data = [
                f'Какое из утверждений верно относительно {course.title.lower()}?',
                f'Основные принципы изучаемые в курсе {course.title}:',
                f'Что является ключевым понятием в {course.title.lower()}?',
                f'Практическое применение знаний из курса {course.title}:',
                f'Какой метод наиболее эффективен при изучении {course.title.lower()}?'
            ]
            
            for i, question_text in enumerate(questions_data):
                question = MCQuestion.objects.create(
                    content=question_text,
                    explanation=f'Пояснение к вопросу {i+1} по курсу {course.title}',
                    choice_order='random'
                )
                question.quiz.add(quiz)
                
                # Добавляем 4 варианта ответа
                choices_data = [
                    ('Первый вариант ответа', True if i == 0 else False),
                    ('Второй вариант ответа', True if i == 1 else False),
                    ('Третий вариант ответа', True if i == 2 else False),
                    ('Четвертый вариант ответа', True if i == 3 else False)
                ]
                
                # Делаем один случайный ответ правильным
                correct_idx = random.randint(0, 3)
                for j, (choice_text, _) in enumerate(choices_data):
                    Choice.objects.create(
                        question=question,
                        choice_text=choice_text,
                        correct=(j == correct_idx)
                    )
        
        print("Создание новостей и событий...")
        # 11. СОЗДАНИЕ НОВОСТЕЙ И СОБЫТИЙ
        news_data = [
            {
                'title': 'Начало нового учебного года',
                'summary': 'Поздравляем всех студентов и преподавателей с началом нового 2024/2025 учебного года!',
                'posted_as': 'News'
            },
            {
                'title': 'Научная конференция студентов',
                'summary': 'Приглашаем всех студентов принять участие в ежегодной научной конференции.',
                'posted_as': 'Event'
            },
            {
                'title': 'Обновление системы электронного обучения',
                'summary': 'Внедрены новые функции для улучшения процесса обучения.',
                'posted_as': 'News'
            },
            {
                'title': 'День открытых дверей',
                'summary': 'Приглашаем абитуриентов познакомиться с нашими программами обучения.',
                'posted_as': 'Event'
            },
            {
                'title': 'Стипендиальная программа',
                'summary': 'Объявлен конкурс на получение повышенной стипендии для лучших студентов.',
                'posted_as': 'News'
            }
        ]
        
        for news_item in news_data:
            NewsAndEvents.objects.create(**news_item)
        
        print("Создание родительских аккаунтов...")
        # 12. СОЗДАНИЕ РОДИТЕЛЕЙ (для первых 10 студентов)
        for i, student in enumerate(students[:10]):
            parent_user = User.objects.create(
                username=f'parent{i+1:02d}',
                email=f'parent{i+1:02d}@skylearn.com',
                password=make_password('parent123'),
                first_name=f'Родитель_{i+1}',
                last_name=student.student.last_name,
                is_parent=True,
                phone=f"+7900{random.randint(1000000, 9999999)}",
                gender=random.choice(['M', 'F'])
            )
            
            Parent.objects.create(
                user=parent_user,
                student=student,
                first_name=parent_user.first_name,
                last_name=parent_user.last_name,
                phone=parent_user.phone,
                email=parent_user.email,
                relation_ship=random.choice(['Father', 'Mother'])
            )

    print("\n=== База данных успешно заполнена! ===")
    
    # Подсчет созданных объектов
    users_count = User.objects.count()
    students_count = Student.objects.count()
    teachers_count = User.objects.filter(is_lecturer=True).count()
    courses_count = Course.objects.count()
    programs_count = Program.objects.count()
    quizzes_count = Quiz.objects.count()
    news_count = NewsAndEvents.objects.count()
    parents_count = Parent.objects.count()
    taken_courses_count = TakenCourse.objects.count()
    
    print(f"\nСтатистика созданных данных:")
    print(f"- Всего пользователей: {users_count}")
    print(f"  * Студентов: {students_count}")
    print(f"  * Преподавателей: {teachers_count}")
    print(f"  * Родителей: {parents_count}")
    print(f"- Программ обучения: {programs_count}")
    print(f"- Курсов: {courses_count}")
    print(f"- Записей на курсы (с оценками): {taken_courses_count}")
    print(f"- Квизов: {quizzes_count}")
    print(f"- Новостей и событий: {news_count}")
    
    print(f"\n=== ДАННЫЕ ДЛЯ ВХОДА ===")
    print(f"АДМИНИСТРАТОР:")
    print(f"  Логин: admin")
    print(f"  Пароль: admin123")
    
    print(f"\nПРЕПОДАВАТЕЛИ (пароль для всех: teacher123):")
    for teacher in User.objects.filter(is_lecturer=True)[:5]:
        print(f"  Логин: {teacher.username} | Имя: {teacher.get_full_name}")
    
    print(f"\nСТУДЕНТЫ (пароль для всех: student123):")
    for student in Student.objects.all()[:10]:
        user = student.student
        print(f"  Логин: {user.username} | Имя: {user.get_full_name} | Программа: {student.program.title}")
    
    print(f"\nРОДИТЕЛИ (пароль для всех: parent123):")
    for parent in Parent.objects.all()[:5]:
        print(f"  Логин: {parent.user.username} | Имя: {parent.first_name} {parent.last_name}")
    
    print(f"\n=== ГОТОВО! Можете входить в систему ===")

if __name__ == '__main__':
    seed_database()