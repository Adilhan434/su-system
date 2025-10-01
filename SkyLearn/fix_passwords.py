#!/usr/bin/env python
"""
Скрипт для проверки и исправления паролей пользователей
"""
import os
import sys
import django

# Настройка Django
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.hashers import make_password, check_password
from accounts.models import User

def fix_passwords():
    print("=== ПРОВЕРКА И ИСПРАВЛЕНИЕ ПАРОЛЕЙ ===")
    
    # Исправляем пароли для всех пользователей
    
    # 1. Администратор
    try:
        admin = User.objects.get(username='admin')
        admin.password = make_password('admin123')
        admin.save()
        print("✅ Пароль администратора исправлен")
    except User.DoesNotExist:
        print("❌ Администратор не найден")
    
    # 2. Преподаватели
    lecturers = User.objects.filter(is_lecturer=True)
    for lecturer in lecturers:
        lecturer.password = make_password('teacher123')
        lecturer.save()
    print(f"✅ Пароли {lecturers.count()} преподавателей исправлены")
    
    # 3. Студенты
    students = User.objects.filter(is_student=True)
    for student in students:
        student.password = make_password('student123')
        student.save()
    print(f"✅ Пароли {students.count()} студентов исправлены")
    
    # 4. Родители
    parents = User.objects.filter(is_parent=True)
    for parent in parents:
        parent.password = make_password('parent123')
        parent.save()
    print(f"✅ Пароли {parents.count()} родителей исправлены")
    
    print("\n=== ТЕСТИРОВАНИЕ ВХОДА ===")
    
    # Проверяем пароли
    admin = User.objects.get(username='admin')
    if check_password('admin123', admin.password):
        print("✅ Пароль администратора работает")
    else:
        print("❌ Пароль администратора НЕ работает")
    
    lecturer = User.objects.filter(is_lecturer=True).first()
    if lecturer and check_password('teacher123', lecturer.password):
        print(f"✅ Пароль преподавателя {lecturer.username} работает")
    else:
        print(f"❌ Пароль преподавателя {lecturer.username if lecturer else 'None'} НЕ работает")
    
    student = User.objects.filter(is_student=True).first()
    if student and check_password('student123', student.password):
        print(f"✅ Пароль студента {student.username} работает")
    else:
        print(f"❌ Пароль студента {student.username if student else 'None'} НЕ работает")
    
    print("\n=== АКТУАЛЬНЫЕ ДАННЫЕ ДЛЯ ВХОДА ===")
    print("АДМИНИСТРАТОР:")
    print(f"  Логин: admin")
    print(f"  Пароль: admin123")
    
    print(f"\nПРЕПОДАВАТЕЛИ (пароль для всех: teacher123):")
    for lecturer in User.objects.filter(is_lecturer=True)[:5]:
        print(f"  Логин: {lecturer.username} | Имя: {lecturer.get_full_name}")
    
    print(f"\nСТУДЕНТЫ (пароль для всех: student123):")
    for student in User.objects.filter(is_student=True)[:10]:
        print(f"  Логин: {student.username} | Имя: {student.get_full_name}")
    
    print(f"\nРОДИТЕЛИ (пароль для всех: parent123):")
    for parent in User.objects.filter(is_parent=True)[:5]:
        print(f"  Логин: {parent.username} | Имя: {parent.get_full_name}")

if __name__ == '__main__':
    fix_passwords()
