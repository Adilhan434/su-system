#!/usr/bin/env python3
"""
Скрипт для массового добавления русских переводов в django.po файл
"""

# Основные переводы для приложения
TRANSLATIONS = {
    # Validators
    'Enter a valid username. This value may contain only English letters, numbers, and @/./+/-/_ characters.': 
        'Введите корректное имя пользователя. Это значение может содержать только английские буквы, цифры и символы @/./+/-/_.',
    
    # Course models messages
    "The program '{instance}' has been {verb}.": "Программа '{instance}' была {verb}.",
    "The program '{instance}' has been deleted.": "Программа '{instance}' была удалена.",
    "The course '{instance}' has been {verb}.": "Курс '{instance}' был {verb}.",
    "The course '{instance}' has been deleted.": "Курс '{instance}' был удален.",
    "allocated_lecturer": "назначенный_преподаватель",
    "allocated_course": "назначенный_курс",
    
    # File/Video uploads
    "The file '{instance.title}' has been uploaded to the course '{instance.course}'.":
        "Файл '{instance.title}' был загружен в курс '{instance.course}'.",
    "The file '{instance.title}' of the course '{instance.course}' has been updated.":
        "Файл '{instance.title}' курса '{instance.course}' был обновлен.",
    "The file '{instance.title}' of the course '{instance.course}' has been deleted.":
        "Файл '{instance.title}' курса '{instance.course}' был удален.",
    "Valid video formats: mp4, mkv, wmv, 3gp, f4v, avi, mp3":
        "Допустимые форматы видео: mp4, mkv, wmv, 3gp, f4v, avi, mp3",
    "The video '{instance.title}' has been uploaded to the course {instance.course}.":
        "Видео '{instance.title}' было загружено в курс {instance.course}.",
    "The video '{instance.title}' of the course '{instance.course}' has been updated.":
        "Видео '{instance.title}' курса '{instance.course}' было обновлено.",
    "The video '{instance.title}' of the course '{instance.course}' has been deleted.":
        "Видео '{instance.title}' курса '{instance.course}' было удалено.",
    "NOTE: Only department head can offer semester courses":
        "ПРИМЕЧАНИЕ: Только заведующий кафедрой может предлагать семестровые курсы",
        
    # Quiz models
    "User Progress": "Прогресс пользователя",
    "User progress records": "Записи прогресса пользователя",
    "error": "ошибка",
    "category does not exist or invalid score": "категория не существует или неверный балл",
    "Question set of the quiz is empty. Please configure questions properly":
        "Набор вопросов викторины пуст. Пожалуйста, настройте вопросы правильно",
    "Can see completed exams.": "Может видеть завершенные экзамены.",
    "You have passed this quiz, congratulation": "Вы прошли эту викторину, поздравляем",
    "You failed this quiz, give it one chance again.": "Вы не прошли эту викторину, попробуйте еще раз.",
    "Figure": "Рисунок",
    "Add an image for the question if it's necessary.": "Добавьте изображение к вопросу, если это необходимо.",
    "Enter the question text that you want displayed": "Введите текст вопроса, который вы хотите отобразить",
    
    # UI Elements
    "Add Lecturer": "Добавить преподавателя",
    "Download pdf": "Скачать PDF",
    "ID No.": "№ ID",
    "Full Name": "Полное имя",
    "Mob No.": "Номер тел.",
    "Address/city": "Адрес/город",
    "Last login": "Последний вход",
    "Action": "Действие",
    "Download PDF": "Скачать PDF",
    "Delete": "Удалить",
    "No Lecturer(s).": "Нет преподавателей.",
    "Add Lecturer Now.": "Добавить преподавателя сейчас.",
    "Add Student": "Добавить студента",
    "No Student.": "Нет студентов.",
    "Add Student Now.": "Добавить студента сейчас.",
    
    # Profile and Account
    "Last login:": "Последний вход:",
    "Role:": "Роль:",
    "Edit Profile": "Редактировать профиль",
    "Change password": "Изменить пароль",
    "No courses assigned!": "Курсы не назначены!",
    "First Name:": "Имя:",
    "Last Name:": "Фамилия:",
    "ID No.:": "№ ID:",
    "Applicant Info": "Информация о заявителе",
    "School:": "Школа:",
    "Hawas Preparatory School": "Подготовительная школа Хавас",
    "Level:": "Уровень:",
    "Contact Info": "Контактная информация",
    "Email:": "Электронная почта:",
    "Tel No.:": "Номер тел.:",
    "Address/city:": "Адрес/город:",
    "Important Dates": "Важные даты",
    "Academic Year:": "Учебный год:",
    "Registered Date:": "Дата регистрации:",
    
    # Course related
    "Course Detail": "Детали курса",
    "Other Info": "Другая информация",
    "Course Allocation Form": "Форма распределения курсов",
    "Allocation list": "Список распределений",
    "Allocate Now": "Распределить сейчас",
    "Edit or Update": "Редактировать или обновить",
    "Deallocate": "Отменить распределение",
    "No Course Allocated.": "Курсы не распределены.",
    "Allocate now": "Распределить сейчас",
    "Course Registration": "Регистрация на курс",
    "Course Add": "Добавление курса",
    "Drop": "Отказаться",
    "Calender is off": "Календарь выключен",
    "Check the university calender": "Проверьте университетский календарь",
    "Save Score": "Сохранить оценку",
    
    # Search
    "Search result for": "Результат поиска для",
    "Search": "Поиск",
    "result": "результат",
    "Program of": "Программа",
    "Date:": "Дата:",
    "quiz": "викторина",
    "Course:": "Курс:",
    "Search by:": "Поиск по:",
    "Title or Description": "Название или описание",
    "Title, Code or Description": "Название, код или описание",
    "Title, Description or Category(practice, assignment and exam)":
        "Название, описание или категория (практика, задание и экзамен)",
        
    # Admin Panel
    "Manage": "Управлять",
    "students": "студенты",
    "sessions": "сессии",
    "semesters": "семестры",
    "Switch": "Переключить",
    "programs": "программы",
    "course allocations": "распределения курсов",
    
    # Settings
    "Password Change": "Изменение пароля",
    "Account setting": "Настройки аккаунта",
    "Account Settings": "Настройки аккаунта",
    "Update Profile": "Обновить профиль",
    
    # Upload
    "File upload": "Загрузка файла",
    "File upload for": "Загрузка файла для",
    "File Upload Form": "Форма загрузки файла",
    "Upload": "Загрузить",
    "Cancel": "Отмена",
    "Video upload": "Загрузка видео",
    "Video upload for": "Загрузка видео для",
    "Video Upload Form": "Форма загрузки видео",
    "No video description set.": "Описание видео не задано.",
    
    # Quiz interface
    "Start quiz": "Начать викторину",
    "You will only get one attempt at this quiz": "У вас будет только одна попытка прохождения этой викторины",
    "Result of": "Результат",
    "for": "для",
    "Completed Exams": "Завершенные экзамены",
    "Marking": "Оценка",
    "Quiz title": "Название викторины",
    "User": "Пользователь",
    "Score": "Баллы",
    "Completed": "Завершено",
    "User answer": "Ответ пользователя",
    "incorrect": "неправильно",
    "Toggle whether correct": "Переключить правильность",
    "All Quizzes": "Все викторины",
    "List of complete exams": "Список завершенных экзаменов",
    "Filter": "Фильтр",
    "View details": "Посмотреть детали",
    "No completed exams for you": "У вас нет завершенных экзаменов",
    
    # Django forms
    "This field is required.": "Это поле обязательно.",
    "Enter a valid value.": "Введите корректное значение.",
    "Enter a valid URL.": "Введите корректный URL.",
    "Enter a valid integer.": "Введите корректное целое число.",
    "Enter a valid email address.": "Введите корректный адрес электронной почты.",
    "Enter a number.": "Введите число.",
    "Enter a valid date.": "Введите корректную дату.",
    "Enter a valid time.": "Введите корректное время.",
    "Enter a valid date/time.": "Введите корректную дату/время.",
    
    # Common actions
    "Edit": "Редактировать",
    "ago": "назад",
    "School news and events will appear here.": "Школьные новости и события будут отображаться здесь.",
    "Post form": "Форма поста",
    "Post Form": "Форма поста",
    "Semester list": "Список семестров",
    "Add New Semester": "Добавить новый семестр",
    "Semester List": "Список семестров",
    "Is Current semester": "Текущий семестр",
    "Next Semester Begins": "Начало следующего семестра",
    "Actions": "Действия",
    "No Semester.": "Нет семестров.",
    "Add Semester Now.": "Добавить семестр сейчас.",
    "Semester Form": "Форма семестра",
    "Semester Add & update Form": "Форма добавления и обновления семестра",
    
    # Login and registration
    "Register | Learning management system": "Регистрация | Система управления обучением",
    "Create Your Account": "Создайте свой аккаунт",
    "Login Form": "Форма входа",
    "SIGN UP": "ЗАРЕГИСТРИРОВАТЬСЯ",
    "Already Registered ?": "Уже зарегистрированы?",
    "Login": "Войти",
    
    # Results
    "Quiz Results for": "Результаты викторины для",
    "Result": "Результат",
    "Calculating your result...": "Подсчет вашего результата...",
    "Quiz result": "Результат викторины",
    "You answered": "Вы ответили",
    "questions correctly out of": "вопросов правильно из",
    "giving you": "что дает вам",
    "%% correct": "%% правильных",
    "Review the questions below and try the quiz again in the future":
        "Просмотрите вопросы ниже и попробуйте пройти викторину снова в будущем",
    "The result of this quiz will be stored in your progress section":
        "Результат этой викторины будет сохранен в разделе вашего прогресса",
    "so you can review and monitor your progression":
        "чтобы вы могли просматривать и отслеживать свой прогресс",
    "Your session score is": "Ваш счет за сессию",
    "out of a possible": "из возможных",
    "No explanation set for this question.": "Объяснение для этого вопроса не задано.",
    "Your answer": "Ваш ответ",
}

def update_po_file():
    po_file_path = '/Users/adminbaike/su-system/SkyLearn/locale/ru/LC_MESSAGES/django.po'
    
    # Читаем содержимое файла
    with open(po_file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Обновляем переводы
    for english, russian in TRANSLATIONS.items():
        # Создаем паттерн для поиска
        pattern = f'msgid "{english}"\nmsgstr ""'
        replacement = f'msgid "{english}"\nmsgstr "{russian}"'
        
        if pattern in content:
            content = content.replace(pattern, replacement)
            print(f"Обновлен перевод: {english[:50]}...")
    
    # Записываем обновленное содержимое
    with open(po_file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"Обновление завершено. Проверьте файл {po_file_path}")

if __name__ == "__main__":
    update_po_file()
