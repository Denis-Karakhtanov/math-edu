from django.urls import resolve, reverse

def breadcrumbs(request):
    """
    Возвращает список крошек для текущего пути.
    """
    # главная страница — без крошек
    if request.path == '/':
        return {}

    # пробуем получить имя урла
    try:
        match = resolve(request.path)
        url_name = match.url_name or ''
    except:
        url_name = ''

    # Простейший вариант — список (название, ссылка)
    crumbs = [("Главная", "/")]

    # Для каждого урла можно прописать человекочитаемое название
    mapping = {
        # Главная (приватная панель)
        "dashboard": "Панель управления",

        # Публичные страницы / общая информация
        "public_home": "Главная",
        "about": "О проекте",
        "contact": "Контакты",
        "faq": "FAQ",
        "university_info": "Сведения об Университете",

        # Публичный каталог курсов/модулей/тестов
        "public_course_list": "Курсы",
        "public_course_detail": "Детали курса",
        "public_module_list": "Модули",
        "public_module_detail": "Детали модуля",
        "public_test_list": "Тесты",
        "public_test_detail": "Детали теста",

        # Курсы (админ/преподавательские маршруты)
        "course_list": "Курсы (управление)",
        "course_create": "Создание курса",
        "course_edit": "Редактирование курса",
        "course_delete": "Удаление курса",

        # Модули (админ)
        "module_list": "Модули (управление)",
        "module_create": "Создание модуля",
        "module_edit": "Редактирование модуля",
        "module_delete": "Удаление модуля",
        "module_detail": "Детали модуля",

        # Тесты (админ/преподаватель)
        "test_list": "Тесты (управление)",
        "test_detail": "Детали теста",
        "test_take": "Прохождение теста",
        "test_create": "Создание теста",
        "test_edit": "Редактирование теста",
        "test_delete": "Удаление теста",

        # Результаты
        "result_list": "Результаты",
        "result_create": "Создание результата",
        "result_edit": "Редактирование результата",
        "result_delete": "Удаление результата",

        # Аккаунты
        "signup": "Регистрация",
        "login": "Вход",
        "logout": "Выход",
        "password_change": "Смена пароля",
        "password_change_done": "Пароль изменен",

        # Проверка работ
        "submissions_pending": "Требуют проверки",
        "grade_submission": "Оценивание работы",

        # Отчёты
        "report_list": "Мои отчеты",
        "report_create": "Создание отчета",
        "report_delete": "Удаление отчета",
        "report_download": "Скачивание отчета",
        "system_reports": "Системные отчеты",
        "generate_course_report": "Генерация отчёта по курсу",
        "serve_report_file": "Скачивание отчёта",

        # Загрузки
        "upload_submission_file": "Загрузка файла ответа",

        # Управление пользователями
        "user_management": "Управление пользователями",
        "create_user": "Создание пользователя",

        # Дашборды по ролям
        "admin_dashboard": "Панель администратора",
        "instructor_dashboard": "Панель преподавателя",
        "student_dashboard": "Панель студента",

        # Страницы студентов
        "student_courses": "Мои курсы",
        "student_tests": "Мои тесты",
        "student_results": "Мои результаты",

        # Страницы преподавателей
        "instructor_progress": "Прогресс студентов",

        # Система обучения
        "learning_catalog": "Каталог обучения",
        "learning_topic_detail": "Тема обучения",
        "lesson_detail": "Урок",
        "learning_progress": "Мой прогресс",
        "mark_lesson_completed": "Отметить урок завершенным",
        "update_lesson_time": "Обновить время изучения",

        # API и служебные endpoints
        "api_course_stats": "Статистика курса",
        "api_test_stats": "Статистика теста",
        "api_user_stats": "Статистика пользователя",
    }

    # Динамическое построение хлебных крошек на основе URL
    if url_name in mapping:
        # Для вложенных страниц добавляем промежуточные крошки
        if url_name in ['public_course_detail', 'module_detail', 'test_detail', 
                       'course_edit', 'course_delete', 'module_edit', 'module_delete',
                       'test_edit', 'test_delete', 'result_edit', 'result_delete']:
            
            # Для деталей курса
            if url_name in ['public_course_detail', 'course_edit', 'course_delete']:
                crumbs.append(("Курсы", reverse('public_course_list')))
            
            # Для деталей модуля
            elif url_name in ['module_detail', 'module_edit', 'module_delete']:
                crumbs.append(("Модули", reverse('public_module_list')))
            
            # Для деталей теста
            elif url_name in ['test_detail', 'test_edit', 'test_delete', 'test_take']:
                crumbs.append(("Тесты", reverse('public_test_list')))
            
            # Для результатов
            elif url_name in ['result_edit', 'result_delete']:
                crumbs.append(("Результаты", reverse('result_list')))
        
        # Для страниц обучения
        elif url_name in ['learning_topic_detail', 'lesson_detail']:
            crumbs.append(("Обучение", reverse('learning_catalog')))
            if url_name == 'lesson_detail':
                # Нужно получить topic из контекста или из URL
                try:
                    topic_id = match.kwargs.get('topic_id')
                    if topic_id:
                        from .models import LearningTopic
                        topic = LearningTopic.objects.get(topic_id=topic_id)
                        crumbs.append((topic.title, reverse('learning_topic_detail', args=[topic_id])))
                except:
                    pass
        
        # Для страниц управления
        elif url_name in ['course_edit', 'course_create', 'course_delete']:
            crumbs.append(("Управление курсами", reverse('course_list')))
        
        elif url_name in ['module_edit', 'module_create', 'module_delete']:
            crumbs.append(("Управление модулями", reverse('module_list')))
        
        elif url_name in ['test_edit', 'test_create', 'test_delete']:
            crumbs.append(("Управление тестами", reverse('test_list')))
        
        elif url_name in ['result_edit', 'result_create', 'result_delete']:
            crumbs.append(("Управление результатами", reverse('result_list')))
        
        elif url_name in ['report_create', 'report_delete']:
            crumbs.append(("Отчеты", reverse('report_list')))

        # Добавляем финальную крошку
        crumbs.append((mapping[url_name], request.path))

    return {"breadcrumbs": crumbs}

def roles(request):
    user = getattr(request, "user", None)
    
    return {
        "is_student": user and user.is_authenticated and user.is_student(),
        "is_instructor": user and user.is_authenticated and user.is_instructor(),
        "is_admin": user and user.is_authenticated and user.is_admin(),
        "user_role": user.role if user and user.is_authenticated else None,
    }

def menu_permissions(request):
    """Определяет доступные пункты меню для разных ролей"""
    user = getattr(request, "user", None)
    
    if not user or not user.is_authenticated:
        return {
            "show_dashboard": False,
            "show_course_management": False,
            "show_test_management": False,
            "show_report_management": False,
            "show_user_management": False,
            "show_submission_review": False,
            "show_learning_system": False,
        }
    
    return {
        "show_dashboard": True,
        "show_course_management": user.is_instructor() or user.is_admin(),
        "show_test_management": user.is_instructor() or user.is_admin(),
        "show_report_management": user.is_instructor() or user.is_admin(),
        "show_user_management": user.is_admin(),
        "show_submission_review": user.is_instructor() or user.is_admin(),
        "show_learning_system": user.is_student() or user.is_instructor() or user.is_admin(),
    }

def submissions_count(request):
    """Добавляет количество работ на проверку в контекст"""
    if request.user.is_authenticated:
        from .models import Submission, Course
        
        if request.user.is_instructor() and hasattr(request.user, 'instructor'):
            # Для преподавателей - только работы по их курсам
            instructor_courses = Course.objects.filter(instructor=request.user.instructor)
            pending_count = Submission.objects.filter(
                test__module__course__in=instructor_courses,
                status='submitted'
            ).count()
        elif request.user.is_admin():
            # Для администраторов - все работы на проверке
            pending_count = Submission.objects.filter(status='submitted').count()
        else:
            pending_count = 0
            
        return {'submissions_pending_count': pending_count}
    
    return {'submissions_pending_count': 0}