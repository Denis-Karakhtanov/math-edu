import json
import os
from django.http import Http404, HttpResponse, HttpResponseForbidden, JsonResponse
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login as auth_login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.cache import never_cache
from django.core.files.storage import FileSystemStorage
from django.core.mail import send_mail
from django.conf import settings
from django.db.models import Q, Count, Avg, Sum
from django.db import connection
from .forms import ContactForm, CustomUserCreationForm
from .models import *
from .utils import safe_filename, ensure_dir
from datetime import datetime
from django.utils import timezone
from .report_utils import ReportGenerator, save_report_file
from .decorators import *


@login_required
@instructor_required
def generate_course_report(request, course_id, fmt):
    """Генерация отчета по курсу в указанном формате"""
    try:
        course = get_object_or_404(Course, course_id=course_id)
        
        # Проверка прав - только ответственный преподаватель или администратор
        if not (request.user.is_admin or 
                (request.user.is_instructor and hasattr(request.user, 'instructor') and 
                 course.instructor == request.user.instructor)):
            return HttpResponseForbidden("У вас нет прав для генерации отчета по этому курсу")
        
        # Генерация отчета
        report_buffer, error = ReportGenerator.generate_course_report(course_id, fmt, request.user)
        
        if error:
            messages.error(request, error)
            return redirect('course_list')
        
        # Создание записи в базе данных
        report_id = str(uuid.uuid4())
        filename = f"course_report_{course_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{fmt}"
        file_path = save_report_file(report_buffer, filename)
        
        report = Report.objects.create(
            report_id=report_id,
            title=f"Отчет по курсу: {course.title}",
            report_type='course',
            format=fmt,
            course=course,
            generated_by=request.user,
            file_path=file_path
        )
        
        # Определяем Content-Type для скачивания
        content_types = {
            'pdf': 'application/pdf',
            'xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            'docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            'csv': 'text/csv',
        }
        
        content_type = content_types.get(fmt, 'application/octet-stream')
        download_filename = f"{report.title}.{fmt}"
        
        response = HttpResponse(report_buffer.getvalue(), content_type=content_type)
        response['Content-Disposition'] = f'attachment; filename="{download_filename}"'
        
        messages.success(request, f'Отчет по курсу "{course.title}" успешно сгенерирован')
        return response
        
    except Exception as e:
        messages.error(request, f'Ошибка при генерации отчета: {str(e)}')
        return redirect('course_list')


@login_required
def upload_submission_file(request, submission_id):
    """
    Прикрепление файла к существующей Submission.
    POST с multipart/form-data: поле 'file'
    Сохраняем в media/uploads/<student_email>/<uuid>/<origfilename>.
    В Submission.answer_data можно положить путь или URL.
    """
    submission = get_object_or_404(Submission, submission_id=submission_id)
    # права: студент должен быть владельцем, либо преподаватель — разрешено
    if not (request.user.email == submission.student.email or request.user.groups.filter(name="instructor").exists()):
        return HttpResponseForbidden()

    if request.method != "POST":
        return Http404()

    uploaded = request.FILES.get("file")
    if not uploaded:
        return Http404("File missing")

    # безопасное имя
    orig_name = uploaded.name
    safe_name = safe_filename(os.path.splitext(orig_name)[0], os.path.splitext(orig_name)[1].lstrip('.'))
    upload_dir = os.path.join(settings.MEDIA_ROOT, "uploads", submission.student.email, str(submission.submission_id))
    ensure_dir(upload_dir)

    fs = FileSystemStorage(location=upload_dir)
    saved_name = fs.save(safe_name, uploaded)
    saved_path = os.path.join("uploads", submission.student.email, str(submission.submission_id), saved_name)
    file_url = settings.MEDIA_URL + saved_path.replace(os.sep, '/')

    # Сохраняем ссылку в Submission.answer_data (или создайте отдельную таблицу Attachments)
    submission.answer_data = file_url
    submission.save()

    # Ответ: можно вернуть JSON с ссылкой
    from django.http import JsonResponse
    return JsonResponse({"url": file_url})

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)   # сразу логиним нового
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {
        "form": form,
        "page_name": "Регистрация",
    })

@login_required
def dashboard(request):
    """Главная панель с разным контентом для разных ролей"""
    # Импортируем модели в начале функции
    from .models import Student, Enrollment, Test, Submission, Result, Instructor, Course
    
    context = {
        'page_name': 'Панель управления',
        'active_section': 'dashboard',
    }
    
    if request.user.is_student():
        # Контент для студента
        try:
            # Получаем студента связанного с пользователем
            student = Student.objects.get(user=request.user)
            
            # Получаем зачисления студента
            enrollments = Enrollment.objects.filter(student=student)
            
            # Получаем курсы студента
            course_ids = [enrollment.course.course_id for enrollment in enrollments]
            
            # Получаем недавние тесты из курсов студента
            recent_tests = Test.objects.filter(module__course__course_id__in=course_ids)[:5]
            
            # Получаем завершенные тесты студента
            completed_tests = Submission.objects.filter(
                student=student, 
                status='graded'
            ).count()
            
            # Рассчитываем средний балл
            student_results = Result.objects.filter(
                submission__student=student
            )
            average_score = student_results.aggregate(Avg('score'))['score__avg'] if student_results else 0
            
            context.update({
                'student': student,
                'my_courses': enrollments,
                'recent_tests': recent_tests,
                'completed_tests': completed_tests,
                'average_score': round(average_score, 1) if average_score else 0,
                'enrollments_count': enrollments.count(),
                'submissions_count': Submission.objects.filter(student=student).count(),
                'welcome_message': f'Добро пожаловать, {student.user.get_full_name()}!',
            })
            
        except Student.DoesNotExist:
            context.update({
                'error': 'Профиль студента не найден. Обратитесь к администратору.',
                'my_courses': [],
                'recent_tests': [],
                'completed_tests': 0,
                'average_score': 0,
                'enrollments_count': 0,
                'submissions_count': 0,
                'welcome_message': 'Добро пожаловать!',
            })
        except Exception as e:
            import traceback
            context.update({
                'error': f'Ошибка загрузки данных: {str(e)}',
                'my_courses': [],
                'recent_tests': [],
                'completed_tests': 0,
                'average_score': 0,
                'enrollments_count': 0,
                'submissions_count': 0,
                'welcome_message': 'Добро пожаловать!',
            })
            
        return render(request, 'core/student_dashboard.html', context)
        
    elif request.user.is_instructor():
        # Контент для преподавателя
        
        try:
            instructor_courses = Course.objects.filter(instructor__user=request.user)
            pending_submissions = Submission.objects.filter(
                test__module__course__in=instructor_courses,
                status='submitted'
            )
            
            student_count = sum(course.enrollment_set.count() for course in instructor_courses)
            
            context.update({
                'my_courses': instructor_courses,
                'pending_submissions': pending_submissions,
                'student_count': student_count,
                'average_score': 82,  # Заглушка
            })
            
        except Exception as e:
            # В случае ошибки используем безопасные значения
            context.update({
                'my_courses': [],
                'pending_submissions': [],
                'student_count': 0,
                'average_score': 0,
            })
            
        template = 'core/instructor_dashboard.html'
        
    elif request.user.is_admin():
        # Контент для администратора
        from django.contrib.auth import get_user_model
        
        try:
            User = get_user_model()
            
            context.update({
                'user_stats': {
                    'total': User.objects.count(),
                    'admins': User.objects.filter(is_superuser=True).count(),
                    'instructors': User.objects.filter(groups__name='instructor').count() if hasattr(User, 'groups') else 0,
                    'students': User.objects.filter(groups__name='student').count() if hasattr(User, 'groups') else 0,
                },
                'course_stats': {
                    'total': Course.objects.count(),
                    'active': Course.objects.filter(status='open').count(),
                },
                'test_stats': {
                    'total': Test.objects.count(),
                    'auto': Test.objects.filter(test_type='auto').count(),
                    'manual': Test.objects.filter(test_type='manual').count(),
                },
                'submission_stats': {
                    'total': Submission.objects.count(),
                    'pending': Submission.objects.filter(status='submitted').count(),
                },
                'recent_activity': [
                    {'action': 'Вход в систему', 'details': f'Пользователь {request.user.username}', 'timestamp': timezone.now()},
                ],
                'startup_time': '2024-01-01 00:00:00',
                'request_count': 1500,
                'avg_response_time': 120,
            })
            
        except Exception as e:
            # В случае ошибки используем безопасные значения
            context.update({
                'user_stats': {'total': 0, 'admins': 0, 'instructors': 0, 'students': 0},
                'course_stats': {'total': 0, 'active': 0},
                'test_stats': {'total': 0, 'auto': 0, 'manual': 0},
                'submission_stats': {'total': 0, 'pending': 0},
                'recent_activity': [],
                'startup_time': 'N/A',
                'request_count': 0,
                'avg_response_time': 0,
            })
            
        template = 'core/admin_dashboard.html'
    
    else:
        # Резервный шаблон
        template = 'core/dashboard.html'
    
    return render(request, template, context)

@login_required
def course_list(request):
    courses = Course.objects.all().order_by('title')
    return render(request, "core/course_list.html", {
        "page_name": "Курсы",
        "active_section": "courses",
        "courses": courses,
    })

@login_required
@content_management_allowed
def course_create(request):
    if request.method == 'POST':
        # Обработка создания курса
        course_id = str(uuid.uuid4())  # Генерируем ID для нового курса
        title = request.POST.get('title')
        description = request.POST.get('description')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        credits = request.POST.get('credits')
        instructor_id = request.POST.get('instructor_id')
        status = request.POST.get('status')
        
        try:
            instructor = Instructor.objects.get(instructor_id=instructor_id)
            course = Course.objects.create(
                course_id=course_id,
                title=title,
                description=description,
                start_date=start_date,
                end_date=end_date if end_date else None,
                credits=credits,
                instructor=instructor,
                status=status
            )
            
            messages.success(request, 'Курс успешно создан')
            return redirect('course_list')
        except Exception as e:
            messages.error(request, f'Ошибка при создании курса: {str(e)}')
    
    # Получаем всех преподавателей для выпадающего списка
    instructors = Instructor.objects.all().select_related('user')
    
    return render(request, 'core/course_form.html', {
        'instructors': instructors,
        'page_name': 'Создание курса'
    })

@login_required
@content_management_allowed
def course_edit(request, pk):
    course = get_object_or_404(Course, course_id=pk)
    
    # Проверка прав: только администратор или преподаватель курса
    if not (request.user.is_admin or 
            (request.user.is_instructor and course.instructor.user == request.user)):
        return HttpResponseForbidden("У вас нет прав для редактирования этого курса")
    
    if request.method == 'POST':
        # Обработка формы
        title = request.POST.get('title')
        description = request.POST.get('description')
        start_date = request.POST.get('start_date')
        end_date = request.POST.get('end_date')
        credits = request.POST.get('credits')
        instructor_id = request.POST.get('instructor_id')
        status = request.POST.get('status')
        
        try:
            instructor = Instructor.objects.get(instructor_id=instructor_id)
            course.title = title
            course.description = description
            course.start_date = start_date
            course.end_date = end_date if end_date else None
            course.credits = credits
            course.instructor = instructor
            course.status = status
            course.save()
            
            messages.success(request, 'Курс успешно обновлен')
            return redirect('course_list')
        except Exception as e:
            messages.error(request, f'Ошибка при обновлении курса: {str(e)}')
    
    # Получаем всех преподавателей для выпадающего списка
    instructors = Instructor.objects.all().select_related('user')
    
    return render(request, 'core/course_form.html', {
        'course': course,
        'instructors': instructors,
        'page_name': 'Редактирование курса'
    })

@login_required
@instructor_required
def course_delete(request, pk):
    course = get_object_or_404(Course, course_id=pk)
    if request.method == "POST":
        course.delete()
        return redirect("course_list")
    return render(request, "core/course_confirm_delete.html", {
        "page_name": "Удалить курс",
        "active_section": "courses",
        "course": course,
    })

@login_required
def module_list(request):
    # получаем все модули вместе с курсом
    modules = Module.objects.select_related('course').order_by('course__title', 'position')
    return render(request, "core/module_list.html", {
        "page_name": "Модули",
        "active_section": "modules",
        "modules": modules,
    })

@login_required
@instructor_required
def module_create(request):
    courses = Course.objects.all()
    if request.method == "POST":
        # читаем из POST
        title = request.POST.get("title")
        description = request.POST.get("description", "")
        position = request.POST.get("position") or 0
        course_id = request.POST.get("course_id")
        release_date = request.POST.get("release_date") or None
        estimated_duration = request.POST.get("estimated_duration") or None
        is_mandatory = bool(request.POST.get("is_mandatory"))

        Module.objects.create(
            title=title,
            description=description,
            position=position,
            course_id=course_id,
            release_date=release_date,
            estimated_duration=estimated_duration,
            is_mandatory=is_mandatory,
        )
        return redirect("module_list")

    return render(request, "core/module_form.html", {
        "page_name": "Создать модуль",
        "active_section": "modules",
        "module": None,
        "courses": courses,
    })

@login_required
@instructor_required
def module_edit(request, pk):
    module = get_object_or_404(Module, module_id=pk)
    courses = Course.objects.all()
    if request.method == "POST":
        module.title = request.POST.get("title")
        module.description = request.POST.get("description", "")
        module.position = request.POST.get("position") or 0
        module.course_id = request.POST.get("course_id")
        module.release_date = request.POST.get("release_date") or None
        module.estimated_duration = request.POST.get("estimated_duration") or None
        module.is_mandatory = bool(request.POST.get("is_mandatory"))
        module.save()
        return redirect("module_list")

    return render(request, "core/module_form.html", {
        "page_name": "Редактировать модуль",
        "active_section": "modules",
        "module": module,
        "courses": courses,
    })

@login_required
@instructor_required
def module_delete(request, pk):
    module = get_object_or_404(Module, module_id=pk)
    if request.method == "POST":
        module.delete()
        return redirect("module_list")

    return render(request, "core/module_confirm_delete.html", {
        "page_name": "Удалить модуль",
        "active_section": "modules",
        "module": module,
    })

@login_required
def test_detail(request, pk):
    test = get_object_or_404(Test, test_id=pk)

    # данные для шаблона
    course = getattr(test.module, 'course', None)
    questions = Question.objects.filter(test=test).order_by('question_id')  # или ваше поле
    # проверка зачисления студента
    user_enrolled = False
    attempts_left = None
    if request.user.is_authenticated and hasattr(request.user, 'student'):
        user_enrolled = Enrollment.objects.filter(student__email=request.user.email, course=course).exists()
        # вычисление оставшихся попыток (пример)
        if user_enrolled:
            attempts_done = Result.objects.filter(submission__student__email=request.user.email,
                                                  submission__test__module__course=course).count()
            attempts_left = max(0, test.attempts_allowed - attempts_done)

    context = {
        'test': test,
        'course': course,
        'questions': questions,
        'questions_count': questions.count(),
        'user_enrolled': user_enrolled,
        'attempts_left': attempts_left,
        # другие поля по необходимости
    }
    return render(request, 'core/test_detail.html', context)

from .decorators import test_taking_allowed, content_management_allowed, admin_required

@login_required
@test_taking_allowed
def test_take(request, pk):
    """Прохождение теста для студентов и предпросмотр для преподавателей/админов"""
    test = get_object_or_404(Test, test_id=pk)
    
    # Проверяем, является ли это предпросмотром
    is_preview_mode = request.user.is_instructor() or request.user.is_admin()
    
    # Для студентов проверяем зачисление и попытки
    student = None
    attempts_left = None
    
    if request.user.is_student() and not is_preview_mode:
        try:
            # ПРАВИЛЬНОЕ получение студента через модель Student
            student = Student.objects.get(user=request.user)
            
            # Проверяем зачисление на курс
            is_enrolled = Enrollment.objects.filter(
                student=student,
                course=test.module.course
            ).exists()
            
            if not is_enrolled:
                return render(request, 'core/error.html', {
                    'message': 'Вы не зачислены на курс этого теста'
                })
            
            # Проверяем количество попыток
            submissions_count = Submission.objects.filter(
                student=student,
                test=test
            ).count()
            
            attempts_left = test.attempts_allowed - submissions_count
            if attempts_left <= 0:
                return render(request, 'core/error.html', {
                    'message': 'Превышено количество попыток для этого теста'
                })
                
        except Student.DoesNotExist:
            return render(request, 'core/error.html', {
                'message': 'Профиль студента не найден'
            })
    
    # Получаем вопросы для теста
    questions = Question.objects.filter(test=test)
    
    if request.method == 'POST':
        
        # Если это предпросмотр - делаем редирект на страницу теста
        if is_preview_mode:
            messages.info(request, 'Предпросмотр теста завершен')
            return redirect('test_detail', pk=test.test_id)
        
        # Для студентов обрабатываем ответы
        if request.user.is_student() and student:
            answers = {}
            total_score = 0
            
            # Собираем ответы из формы
            for question in questions:
                answer_key = f'question_{question.question_id}'
                answer_value = request.POST.get(answer_key, '')
                answers[answer_key] = answer_value  # Сохраняем с тем же ключом, что в форме
            
            print(f"DEBUG: Collected {len(answers)} answers")
            print(f"DEBUG: Answers keys: {list(answers.keys())}")
            
            try:
                # Создаем отправку
                submission_count = Submission.objects.filter(
                    student=student, test=test
                ).count()
                
                submission = Submission.objects.create(
                    student=student,
                    test=test,
                    answer_data=json.dumps(answers, ensure_ascii=False),
                    attempt_number=submission_count + 1,
                    status='submitted'
                )
                
                print(f"DEBUG: Submission created: {submission.submission_id}")
                
                # Если тест автоматический - сразу создаем результат
                if test.test_type == 'auto':
                    # Простая логика оценки для демонстрации
                    estimated_score = min(len(answers) * 15, test.max_score)
                    result = Result.objects.create(
                        submission=submission,
                        score=estimated_score,
                        instructor=test.module.course.instructor,
                        feedback='Автоматическая проверка (предварительная оценка)'
                    )
                    # Обновляем статус отправки
                    submission.status = 'graded'
                    submission.save()
                    
                    print(f"DEBUG: Auto result created with score: {estimated_score}")
                    messages.success(request, f'Тест завершен! Предварительный балл: {estimated_score}/{test.max_score}')
                else:
                    messages.success(request, 'Ответы отправлены на проверку преподавателю')
                
                # РЕДИРЕКТ на страницу результатов студента
                return redirect('student_results')
                
            except Exception as e:
                print(f"DEBUG: Error saving submission: {str(e)}")
                import traceback
                print(f"DEBUG: Traceback: {traceback.format_exc()}")
                messages.error(request, f'Ошибка при сохранении результатов: {str(e)}')
    
    # GET запрос - показываем форму теста
    return render(request, 'core/test_take.html', {
        'test': test,
        'questions': questions,
        'is_preview_mode': is_preview_mode,
        'attempts_left': attempts_left
    })

@test_taking_allowed
def test_detail(request, pk):
    """Детали теста с разной информацией для разных ролей"""
    test = get_object_or_404(Test, pk=pk)
    
    context = {
        'test': test,
        'questions': test.question_set.all(),
        'questions_count': test.question_set.count(),
    }
    
    if request.user.is_student():
        # Логика для студентов
        try:
            enrollments = Enrollment.objects.filter(
                student=request.user.student, 
                course=test.module.course
            )
            user_enrolled = enrollments.exists()
            
            if user_enrolled:
                attempts_left = _calculate_attempts_left(request.user.student, test)
            else:
                attempts_left = 0
                
        except Exception as e:
            user_enrolled = False
            attempts_left = 0
        
        context.update({
            'user_enrolled': user_enrolled,
            'attempts_left': attempts_left,
            'page_name': test.title,
        })
        
    elif request.user.is_instructor() or request.user.is_admin():
        # Логика для преподавателей и администраторов
        context.update({
            'is_preview_mode': True,
            'average_score': _get_average_score(test),
            'completion_stats': _get_completion_stats(test),
            'page_name': f'Тест: {test.title}',
        })
    
    return render(request, 'core/test_detail.html', context)

@login_required
def test_list(request):
    # выбираем все тесты вместе с модулем и курсом
    tests = Test.objects.select_related('module__course').order_by('module__course__title', 'module__position', 'title')
    return render(request, "core/test_list.html", {
        "page_name": "Тесты",
        "active_section": "tests",
        "tests": tests,
    })

@login_required
@instructor_required
def test_create(request):
    modules = Module.objects.select_related('course').all().order_by('course__title', 'position')
    if request.method == "POST":
        title            = request.POST.get("title")
        test_type        = request.POST.get("test_type")
        max_score        = request.POST.get("max_score") or 0
        module_id        = request.POST.get("module_id")
        duration         = request.POST.get("duration") or None
        attempts_allowed = request.POST.get("attempts_allowed") or 1
        passing_score    = request.POST.get("passing_score") or 0

        Test.objects.create(
            title=title,
            test_type=test_type,
            max_score=max_score,
            module_id=module_id,
            duration=duration,
            attempts_allowed=attempts_allowed,
            passing_score=passing_score,
        )
        return redirect("test_list")

    return render(request, "core/test_form.html", {
        "page_name": "Создать тест",
        "active_section": "tests",
        "test": None,
        "modules": modules,
    })

@login_required
@instructor_required
def test_edit(request, pk):
    test = get_object_or_404(Test, test_id=pk)
    modules = Module.objects.select_related('course').all().order_by('course__title', 'position')
    if request.method == "POST":
        test.title            = request.POST.get("title")
        test.test_type        = request.POST.get("test_type")
        test.max_score        = request.POST.get("max_score") or 0
        test.module_id        = request.POST.get("module_id")
        test.duration         = request.POST.get("duration") or None
        test.attempts_allowed = request.POST.get("attempts_allowed") or 1
        test.passing_score    = request.POST.get("passing_score") or 0
        test.save()
        return redirect("test_list")

    return render(request, "core/test_form.html", {
        "page_name": "Редактировать тест",
        "active_section": "tests",
        "test": test,
        "modules": modules,
    })

@login_required
@instructor_required
def test_delete(request, pk):
    test = get_object_or_404(Test, test_id=pk)
    if request.method == "POST":
        test.delete()
        return redirect("test_list")

    return render(request, "core/test_confirm_delete.html", {
        "page_name": "Удалить тест",
        "active_section": "tests",
        "test": test,
    })

@login_required
def result_list(request):
    # выбираем все результаты вместе с отправкой и преподавателем
    results = Result.objects.select_related('submission__student',
                                            'submission__test',
                                            'instructor').order_by('-graded_at')
    return render(request, "core/result_list.html", {
        "page_name": "Результаты",
        "active_section": "results",
        "results": results,
    })

@login_required
@instructor_required
def result_create(request):
    submissions = Submission.objects.select_related('student','test').filter(status='pending')
    instructors = Instructor.objects.all()
    if request.method == "POST":
        submission_id = request.POST.get("submission_id")
        instructor_id = request.POST.get("instructor_id")
        score         = request.POST.get("score") or 0
        feedback      = request.POST.get("feedback", "")

        Result.objects.create(
            submission_id=submission_id,
            instructor_id=instructor_id,
            score=score,
            feedback=feedback,
        )
        # можно обновить статус Submission:
        sub = Submission.objects.get(submission_id=submission_id)
        sub.status = 'graded'
        sub.save()
        return redirect("result_list")

    return render(request, "core/result_form.html", {
        "page_name": "Создать результат",
        "active_section": "results",
        "result": None,
        "submissions": submissions,
        "instructors": instructors,
    })

@login_required
@instructor_required
def result_edit(request, pk):
    result = get_object_or_404(Result, result_id=pk)
    submissions = Submission.objects.select_related('student','test').all()
    instructors = Instructor.objects.all()
    if request.method == "POST":
        result.score        = request.POST.get("score") or result.score
        result.feedback     = request.POST.get("feedback", result.feedback)
        result.instructor_id= request.POST.get("instructor_id")
        # изменение submission не рекомендуется, но можно:
        # result.submission_id = request.POST.get("submission_id")
        result.save()
        return redirect("result_list")

    return render(request, "core/result_form.html", {
        "page_name": "Редактировать результат",
        "active_section": "results",
        "result": result,
        "submissions": submissions,
        "instructors": instructors,
    })

@login_required
@instructor_required
def result_delete(request, pk):
    result = get_object_or_404(Result, result_id=pk)
    if request.method == "POST":
        result.delete()
        return redirect("result_list")

    return render(request, "core/result_confirm_delete.html", {
        "page_name": "Удалить результат",
        "active_section": "results",
        "result": result,
    })

@login_required
@instructor_required
def submissions_pending(request):
    """
    Страница со всеми pending Submission для ручной проверки.
    """
    
    # Все отправки для отладки
    all_subs = Submission.objects.all().select_related('student', 'test')
    
    # Фильтруем по условиям
    subs = (
        Submission.objects
        .filter(status='submitted')
        .select_related('student', 'test')
    )
    
    return render(request, "core/submissions_pending.html", {
        "submissions": subs,
        "page_name": "Проверка ответов",
        "active_section": "tests",
    })

@login_required
@instructor_required
def grade_submission(request, submission_id):
    """
    Обработка POST из модального окна: выставляем баллы и комментарий.
    """
    submission = get_object_or_404(
        Submission.objects.select_related('test'),
        submission_id=submission_id
    )

    # ищем своего преподавателя по email
    instructor = get_object_or_404(Instructor, email=request.user.email)

    if request.method == "POST":
        score = int(request.POST.get("score", 0))
        feedback = request.POST.get("feedback", "")
        # создаём результат
        Result.objects.create(
            submission=submission,
            instructor=instructor,
            score=score,
            feedback=feedback
        )
        # меняем статус Submission
        submission.status = "graded"
        submission.save()
        return redirect("submissions_pending")

    # на GET мы не рендерим — форма только через POST
    return redirect("submissions_pending")

@never_cache
def public_home(request):
    # показать несколько курсов/модулей для анонса
    courses = Course.objects.filter(status='open').order_by('title')[:6]
    latest_modules = Module.objects.select_related('course').order_by('-release_date')[:6]
    return render(request, "core/public_home.html", {
        "page_name": "Главная",
        "courses": courses,
        "latest_modules": latest_modules,
    })


def public_course_list(request):
    """Список курсов - для студентов только зачисленные, для остальных все"""
    if request.user.is_authenticated and request.user.is_student:
        # Для студентов - только зачисленные курсы
        try:
            enrollments = Enrollment.objects.filter(student__user=request.user)
            course_ids = []
            for enrollment in enrollments:
                try:
                    if enrollment.course:
                        course_ids.append(enrollment.course.course_id)
                except (ValueError, AttributeError):
                    continue
            
            if course_ids:
                courses = Course.objects.filter(course_id__in=course_ids)
            else:
                courses = Course.objects.none()
                
        except Exception as e:
            courses = Course.objects.none()
            
        context = {
            'courses': courses,
            'page_name': 'Мои курсы',
            'is_student': True,
        }
    else:
        # Для не-студентов и гостей - все курсы
        courses = Course.objects.all()
        context = {
            'courses': courses,
            'page_name': 'Все курсы',
            'is_student': False,
        }
    
    context['active_section'] = 'courses'
    return render(request, 'core/public_course_list.html', context)


def public_course_detail(request, pk):
    course = get_object_or_404(Course, course_id=str(pk))
    modules = Module.objects.filter(course=course).order_by('position')
    # флаг: может ли пользователь записаться/видеть тесты
    can_enroll = request.user.is_authenticated and hasattr(request.user, 'student')
    return render(request, "core/public_course_detail.html", {
        "page_name": course.title,
        "course": course,
        "modules": modules,
        "can_enroll": can_enroll,
    })


def public_module_list(request):
    modules = Module.objects.select_related('course').order_by('course__title', 'position')
    return render(request, "core/public_module_list.html", {
        "page_name": "Модули",
        "modules": modules,
    })


def public_module_detail(request, pk):
    module = get_object_or_404(Module, module_id=pk)
    tests = Test.objects.filter(module=module)
    return render(request, "core/public_module_detail.html", {
        "page_name": module.title,
        "module": module,
        "tests": tests,
    })

@login_required
def module_detail(request, pk):
    """
    Детальная страница модуля для авторизованных пользователей
    с расширенной статистикой
    """
    module = get_object_or_404(
        Module.objects.select_related('course', 'course__instructor__user'),
        module_id=pk
    )
    
    # Получаем тесты модуля с подсчетом вопросов
    tests = module.test_set.annotate(
        question_count=Count('question')
    ).select_related('module__course')
    
    # Общее количество вопросов в модуле
    total_questions = sum(test.question_count for test in tests)
    
    # Для студентов: проверяем зачисление и прогресс
    user_enrolled = False
    student_progress = {}
    if request.user.is_student():
        user_enrolled = Enrollment.objects.filter(
            student__user=request.user,
            course=module.course
        ).exists()
        
        # Получаем прогресс студента по тестам модуля
        if user_enrolled:
            student_submissions = Submission.objects.filter(
                student__user=request.user,
                test__module=module
            ).select_related('test', 'result')
            
            # Создаем словарь прогресса: test_id -> {submitted: bool, score: int}
            for submission in student_submissions:
                student_progress[submission.test.test_id] = {
                    'submitted': True,
                    'score': submission.result.score if hasattr(submission, 'result') else None,
                    'status': submission.status,
                }
    
    # Для преподавателей: статистика по модулю
    module_stats = {}
    if request.user.is_instructor() or request.user.is_admin():
        # Количество студентов на курсе
        student_count = Enrollment.objects.filter(course=module.course).count()
        
        # Статистика по тестам
        test_stats = []
        for test in tests:
            submissions_count = Submission.objects.filter(test=test).count()
            graded_count = Submission.objects.filter(test=test, status='graded').count()
            
            test_stats.append({
                'test_id': test.test_id,
                'title': test.title,
                'submissions_count': submissions_count,
                'graded_count': graded_count,
                'completion_rate': (submissions_count / student_count * 100) if student_count > 0 else 0,
            })
        
        module_stats = {
            'student_count': student_count,
            'test_stats': test_stats,
            'total_questions': total_questions,
        }
    
    context = {
        'module': module,
        'tests': tests,
        'user_enrolled': user_enrolled,
        'student_progress': student_progress,
        'module_stats': module_stats,
        'total_questions': total_questions,
        'page_name': f'Модуль: {module.title}',
        'active_section': 'modules',
    }
    
    return render(request, 'core/module_detail.html', context)

def public_test_list(request):
    """Список тестов - для студентов только по зачисленным курсам"""
    if request.user.is_authenticated and request.user.is_student:
        # Для студентов - только тесты по зачисленным курсам
        try:
            enrollments = Enrollment.objects.filter(student__user=request.user)
            course_ids = []
            for enrollment in enrollments:
                try:
                    if enrollment.course:
                        course_ids.append(enrollment.course.course_id)
                except (ValueError, AttributeError):
                    continue
            
            if course_ids:
                tests = Test.objects.filter(module__course__course_id__in=course_ids)
            else:
                tests = Test.objects.none()
                
        except Exception as e:
            tests = Test.objects.none()
            
        context = {
            'tests': tests,
            'page_name': 'Доступные тесты',
            'is_student': True,
        }
    else:
        # Для не-студентов и гостей - все тесты
        tests = Test.objects.all()
        context = {
            'tests': tests,
            'page_name': 'Все тесты',
            'is_student': False,
        }
    
    context['active_section'] = 'tests'
    return render(request, 'core/public_test_list.html', context)

def public_test_detail(request, pk):
    """Детали теста для публичного просмотра"""
    test = get_object_or_404(Test, pk=pk)
    
    context = {
        'test': test,
        'questions': test.question_set.all(),
        'questions_count': test.question_set.count(),
    }
    
    # Получаем курс через модуль
    course = test.module.course if test.module else None
    
    if request.user.is_authenticated:
        if request.user.is_student:
            # Для студентов проверяем зачисление на курс
            try:
                can_take = Enrollment.objects.filter(
                    student__user=request.user, 
                    course=course
                ).exists()
                
                # Рассчитываем оставшиеся попытки
                if can_take:
                    submissions_count = Submission.objects.filter(
                        student__user=request.user,
                        test=test
                    ).count()
                    attempts_left = max(0, test.attempts_allowed - submissions_count)
                else:
                    attempts_left = 0
                    
            except Exception as e:
                can_take = False
                attempts_left = 0
                
            context.update({
                'can_take': can_take,
                'attempts_left': attempts_left,
                'is_student': True,
            })
            
        elif request.user.is_instructor:
            # Для преподавателей - проверяем, их ли это тест
            try:
                is_my_test = (test.module.course.instructor.user == request.user)
                can_take = is_my_test  # Преподаватели могут проходить только свои тесты
                
                # Для преподавателей всегда есть 1 попытка в режиме предпросмотра
                attempts_left = 1 if is_my_test else 0
                
            except Exception as e:
                can_take = False
                attempts_left = 0
                
            context.update({
                'can_take': can_take,
                'attempts_left': attempts_left,
                'is_instructor': True,
                'is_my_test': can_take,
            })
            
        elif request.user.is_admin:
            # Администраторы могут проходить все тесты
            context.update({
                'can_take': True,
                'attempts_left': 1,  # Всегда 1 попытка в режиме предпросмотра
                'is_admin': True,
            })
    
    context.update({
        'page_name': test.title,
        'active_section': 'public_test_detail',
        'course': course,
    })
    
    return render(request, 'core/public_test_detail.html', context)

def about_page(request):
    return render(request, "core/about.html", {"page_name": "О проекте"})

def contact_page(request):
    """
    Публичная страница Контактов с формой обратной связи.
    Для dev использует консольный backend, в проде — реальный SMTP.
    """
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            name    = form.cleaned_data["name"]
            email   = form.cleaned_data["email"]
            subject = form.cleaned_data["subject"]
            message = form.cleaned_data["message"]

            # Сформируем тело письма
            full_message = f"Сообщение от {name} <{email}>\n\n{message}"

            # Отправим админу (в dev — в консоль)
            try:
                send_mail(
                    subject=f"[Contact] {subject}",
                    message=full_message,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[a[1] for a in getattr(settings, "ADMINS", [])] or [settings.DEFAULT_FROM_EMAIL],
                    fail_silently=False,
                )
                messages.success(request, "Сообщение успешно отправлено. Мы с вами свяжемся.")
            except Exception as e:
                # логируйте e при необходимости
                messages.error(request, "Ошибка при отправке сообщения. Попробуйте позже.")
            return redirect("contact")
    else:
        form = ContactForm()

    return render(request, "core/contact.html", {
        "form": form,
        "page_name": "Контакты",
        "active": "about"  # или 'contact'
    })

def faq_page(request):
    return render(request, "core/faq.html", {"page_name": "FAQ"})

@login_required
@instructor_required
def report_list(request):
    """Список всех отчетов пользователя"""
    # Для администраторов показываем все отчеты, для преподавателей - только их отчеты
    if request.user.is_admin:
        reports = Report.objects.all().order_by('-generated_at')
    else:
        reports = Report.objects.filter(generated_by=request.user).order_by('-generated_at')
    
    # Фильтрация по типу отчета
    report_type_filter = request.GET.get('report_type', '')
    if report_type_filter:
        reports = reports.filter(report_type=report_type_filter)
    
    # Поиск по названию
    search_query = request.GET.get('search', '')
    if search_query:
        reports = reports.filter(title__icontains=search_query)
    
    # Статистика для виджетов - ДОБАВЛЯЕМ ПРАВИЛЬНЫЙ ПОДСЧЕТ
    total_reports = reports.count()
    today_reports = reports.filter(generated_at__date=datetime.now().date()).count()
    
    # Правильно считаем PDF и Excel отчеты
    pdf_reports = reports.filter(format='pdf').count()
    excel_reports = reports.filter(format='xlsx').count()
    docx_reports = reports.filter(format='docx').count()
    csv_reports = reports.filter(format='csv').count()
    
    context = {
        'reports': reports,
        'total_reports': total_reports,
        'today_reports': today_reports,
        'pdf_reports': pdf_reports,
        'excel_reports': excel_reports,
        'docx_reports': docx_reports,
        'csv_reports': csv_reports,
        'report_type_filter': report_type_filter,
        'search_query': search_query,
        'REPORT_TYPES': Report.REPORT_TYPES,
        'page_name': 'Мои отчеты',
        'active_section': 'report_management',
    }
    
    return render(request, 'core/report_list.html', context)

@login_required
@instructor_required
def report_create(request):
    """Создание отчета"""
    from .report_utils import ReportGenerator, save_report_file
    from datetime import datetime
    import uuid
    
    if request.method == 'POST':
        report_type = request.POST.get('report_type')
        format_type = request.POST.get('format')
        
        
        if not report_type or not format_type:
            messages.error(request, 'Заполните все обязательные поля')
            return redirect('report_create')
        
        try:
            report_id = str(uuid.uuid4())
            report_buffer = None
            error = None
            
            if report_type == 'course':
                course_id = request.POST.get('course_id')
                
                if not course_id:
                    messages.error(request, 'Выберите курс для отчета')
                    return redirect('report_create')
                
                # Генерация отчета по курсу
                report_buffer, error = ReportGenerator.generate_course_report(course_id, format_type, request.user)
                
                if not error:
                    course = Course.objects.get(course_id=course_id)
                    filename = f"course_report_{course_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{format_type}"
                    file_path = save_report_file(report_buffer, filename)
                    
                    report = Report.objects.create(
                        report_id=report_id,
                        title=f"Отчет по курсу: {course.title}",
                        report_type=report_type,
                        format=format_type,
                        course=course,
                        generated_by=request.user,
                        file_path=file_path
                    )
                
            elif report_type == 'student':
                student_id = request.POST.get('student_id')
                
                if not student_id:
                    messages.error(request, 'Выберите студента для отчета')
                    return redirect('report_create')
                
                # Генерация отчета по студенту
                report_buffer, error = ReportGenerator.generate_student_report(student_id, format_type, request.user)
                
                if not error:
                    student = Student.objects.get(student_id=student_id)
                    filename = f"student_report_{student_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{format_type}"
                    file_path = save_report_file(report_buffer, filename)
                    
                    report = Report.objects.create(
                        report_id=report_id,
                        title=f"Отчет по студенту: {student.user.get_full_name()}",
                        report_type=report_type,
                        format=format_type,
                        student=student,
                        generated_by=request.user,
                        file_path=file_path
                    )
                
            elif report_type == 'test':
                test_id = request.POST.get('test_id')
                
                if not test_id:
                    messages.error(request, 'Выберите тест для отчета')
                    return redirect('report_create')
                
                # Генерация отчета по тесту
                report_buffer, error = ReportGenerator.generate_test_report(test_id, format_type, request.user)
                
                if not error:
                    test = Test.objects.get(test_id=test_id)
                    filename = f"test_report_{test_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{format_type}"
                    file_path = save_report_file(report_buffer, filename)
                    
                    report = Report.objects.create(
                        report_id=report_id,
                        title=f"Отчет по тесту: {test.title}",
                        report_type=report_type,
                        format=format_type,
                        test=test,
                        generated_by=request.user,
                        file_path=file_path
                    )
            
            elif report_type == 'system':
                # Генерация системного отчета
                report_buffer, error = ReportGenerator.generate_system_report(format_type, request.user)
                
                if not error:
                    filename = f"system_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.{format_type}"
                    file_path = save_report_file(report_buffer, filename)
                    
                    report = Report.objects.create(
                        report_id=report_id,
                        title=f"Системный отчет {datetime.now().strftime('%d.%m.%Y')}",
                        report_type=report_type,
                        format=format_type,
                        generated_by=request.user,
                        file_path=file_path
                    )
            
            if error:
                messages.error(request, error)
                return redirect('report_create')
            
            messages.success(request, f'Отчет успешно создан: {report.title}')
            return redirect('report_list')
            
        except Exception as e:
            import traceback
            messages.error(request, f'Ошибка при создании отчета: {str(e)}')
            return redirect('report_list')
    
    # GET запрос - показываем форму
    context = {
        'courses': Course.objects.all(),
        'students': Student.objects.all().select_related('user'),
        'tests': Test.objects.all().select_related('module__course'),
        'page_name': 'Создание отчета',
        'active_section': 'report_management',
    }
    
    return render(request, 'core/report_create.html', context)

@login_required
@instructor_required
def report_download(request, report_id):
    """Скачивание отчета"""
    try:
        report = get_object_or_404(Report, report_id=report_id)
        print(f"Report file_path: {report.file_path}")
        
        # Проверка прав доступа
        if not (request.user.is_admin or report.generated_by == request.user):
            return HttpResponseForbidden("У вас нет прав для скачивания этого отчета")
        
        if not report.file_path:
            messages.error(request, "Файл отчета недоступен")
            return redirect('report_list')
        
        # Полный путь к файлу
        file_path = os.path.join(settings.MEDIA_ROOT, report.file_path)
        print(f"Full file path: {file_path}")
        print(f"MEDIA_ROOT: {settings.MEDIA_ROOT}")
        
        if not os.path.exists(file_path):
            print(f"File does not exist: {file_path}")
            # Проверим содержимое директории
            reports_dir = os.path.join(settings.MEDIA_ROOT, 'reports')
            if os.path.exists(reports_dir):
                print(f"Files in reports dir: {os.listdir(reports_dir)}")
            messages.error(request, "Файл отчета не найден")
            return redirect('report_list')
        
        # Определяем Content-Type
        content_types = {
            'pdf': 'application/pdf',
            'xlsx': 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
            'docx': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
            'csv': 'text/csv',
        }
        
        content_type = content_types.get(report.format, 'application/octet-stream')
        
        # Генерируем имя файла для скачивания
        filename = f"{report.title}.{report.format}"
        
        # Открываем файл и возвращаем response
        with open(file_path, 'rb') as file:
            response = HttpResponse(file.read(), content_type=content_type)
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            return response
            
    except Exception as e:
        print(f"Error in report_download: {str(e)}")  # ← ДЛЯ ОТЛАДКИ
        messages.error(request, f"Ошибка при скачивании отчета: {str(e)}")
        return redirect('report_list')

@login_required
@instructor_required
def report_delete(request, report_id):
    report = get_object_or_404(Report, report_id=report_id)

    if request.method == 'POST':
        try:
            # Удаляем файл если он существует
            if report.file_path:
                file_full_path = os.path.join(settings.MEDIA_ROOT, report.file_path)
                if os.path.exists(file_full_path):
                    os.remove(file_full_path)

            # Удаляем запись из БД
            with connection.cursor() as cursor:
                cursor.execute("DELETE FROM report WHERE report_id = %s", [report_id])

            messages.success(request, 'Отчет успешно удален!')
            return redirect('report_list')

        except Exception as e:
            messages.error(request, f'Ошибка при удалении отчета: {str(e)}')
            return redirect('report_list')

    # GET request - показать страницу подтверждения
    return render(request, 'core/report_confirm_delete.html', {'report': report})

@admin_required
def user_management(request):
    """Управление пользователями - только для администраторов"""
    users = CustomUser.objects.all().order_by('-date_joined')
    
    # Фильтрация по роли
    role_filter = request.GET.get('role', '')
    if role_filter:
        users = users.filter(role=role_filter)
    
    # Поиск пользователей
    search_query = request.GET.get('search', '')
    if search_query:
        users = users.filter(
            models.Q(username__icontains=search_query) |
            models.Q(email__icontains=search_query) |
            models.Q(first_name__icontains=search_query) |
            models.Q(last_name__icontains=search_query)
        )
    
    if request.method == 'POST':
        action = request.POST.get('action')
        user_id = request.POST.get('user_id')
        
        try:
            user = CustomUser.objects.get(id=user_id)
            
            if action == 'change_role':
                new_role = request.POST.get('new_role')
                if new_role in ['student', 'instructor', 'admin']:
                    user.role = new_role
                    user.save()
                    messages.success(request, f'Роль пользователя {user.username} изменена на {user.get_role_display()}')
            
            elif action == 'toggle_active':
                user.is_active = not user.is_active
                user.save()
                status = "активирована" if user.is_active else "деактивирована"
                messages.success(request, f'Учетная запись {user.username} {status}')
            
            elif action == 'delete_user':
                if user != request.user:  # Запрещаем удалять себя
                    username = user.username
                    user.delete()
                    messages.success(request, f'Пользователь {username} удален')
                else:
                    messages.error(request, 'Нельзя удалить свою учетную запись')
                    
        except CustomUser.DoesNotExist:
            messages.error(request, 'Пользователь не найден')
        
        return redirect('user_management')
    
    # Статистика по ролям
    role_stats = {
        'student': CustomUser.objects.filter(role='student').count(),
        'instructor': CustomUser.objects.filter(role='instructor').count(),
        'admin': CustomUser.objects.filter(role='admin').count(),
        'total': CustomUser.objects.count(),
        'active': CustomUser.objects.filter(is_active=True).count(),
    }
    
    context = {
        'page_name': 'Управление пользователями',
        'active_section': 'user_management',
        'users': users,
        'role_stats': role_stats,
        'role_filter': role_filter,
        'search_query': search_query,
        'ROLE_CHOICES': CustomUser.ROLE_CHOICES,
    }
    
    return render(request, 'core/user_management.html', context)

@admin_required
def create_user(request):
    """Создание нового пользователя - только для администраторов"""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            # Создаем соответствующую запись в таблице Student или Instructor
            if user.role == 'student':
                Student.objects.create(
                    user=user,
                    student_id=f"S{user.id:06d}",
                    enrollment_year=datetime.now().year
                )
                messages.success(request, f'Студент {user.username} успешно создан')
                
            elif user.role == 'instructor':
                Instructor.objects.create(
                    user=user,
                    instructor_id=f"I{user.id:06d}",
                    position="Преподаватель"
                )
                messages.success(request, f'Преподаватель {user.username} успешно создан')
                
            elif user.role == 'admin':
                messages.success(request, f'Администратор {user.username} успешно создан')
            
            return redirect('user_management')
    else:
        form = CustomUserCreationForm()
    
    # Если это AJAX запрос, возвращаем только форму
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'core/partials/user_create_form.html', {'form': form})
    
    return render(request, 'core/user_create.html', {
        'form': form,
        'page_name': 'Создание пользователя',
        'active_section': 'user_management',
    })

@login_required
@student_required
def student_tests(request):
    """
    Страница с доступными тестами для студента
    """
    try:
        # Получаем студента
        student = Student.objects.get(user=request.user)
        
        # Получаем курсы, на которые записан студент
        enrollments = Enrollment.objects.filter(student=student)
        course_ids = [enrollment.course.course_id for enrollment in enrollments]
        
        # Получаем все тесты из курсов студента
        available_tests = Test.objects.filter(
            module__course__course_id__in=course_ids
        ).select_related('module', 'module__course').order_by('module__course__title', 'title')
        
        # Получаем отправки студента для определения прогресса
        student_submissions = Submission.objects.filter(student=student)
        submission_dict = {sub.test_id: sub for sub in student_submissions}
        
        # Группируем тесты по курсам
        tests_by_course = {}
        for test in available_tests:
            course_title = test.module.course.title
            if course_title not in tests_by_course:
                tests_by_course[course_title] = []
            
            # Определяем статус теста для студента
            submission = submission_dict.get(test.test_id)
            if submission:
                if submission.status == 'graded':
                    status = 'graded'
                    status_text = 'Проверен'
                    status_class = 'success'
                else:
                    status = 'submitted'
                    status_text = 'Ожидает проверки'
                    status_class = 'warning'
            else:
                status = 'available'
                status_text = 'Доступен'
                status_class = 'primary'
            
            tests_by_course[course_title].append({
                'test': test,
                'status': status,
                'status_text': status_text,
                'status_class': status_class,
                'submission': submission,
            })
        
        context = {
            'page_name': 'Доступные тесты',
            'active_section': 'my_tests',
            'tests_by_course': tests_by_course,
            'enrollments_count': enrollments.count(),
            'total_tests': available_tests.count(),
            'completed_tests': student_submissions.filter(status='graded').count(),
            'pending_tests': student_submissions.filter(status='submitted').count(),
        }
        
    except Student.DoesNotExist:
        context = {
            'page_name': 'Доступные тесты',
            'active_section': 'my_tests',
            'error': 'Профиль студента не найден',
            'tests_by_course': {},
            'enrollments_count': 0,
            'total_tests': 0,
            'completed_tests': 0,
            'pending_tests': 0,
        }
    except Exception as e:
        context = {
            'page_name': 'Доступные тесты',
            'active_section': 'my_tests',
            'error': f'Ошибка загрузки тестов: {str(e)}',
            'tests_by_course': {},
            'enrollments_count': 0,
            'total_tests': 0,
            'completed_tests': 0,
            'pending_tests': 0,
        }
    
    return render(request, 'core/student_tests.html', context)

@login_required
@student_required
def student_results(request):
    """Страница с результатами студента"""
    try:
        # Получаем профиль студента
        student = Student.objects.get(user=request.user)
        
        # Получаем результаты через Submission -> Result
        results = Result.objects.filter(
            submission__student=student
        ).select_related(
            'submission__test__module__course',
            'submission__student__user',
            'instructor__user'
        ).order_by('-graded_at')
        
        context = {
            'results': results,
            'page_name': 'Мои результаты',
            'active_section': 'results',
        }
        
        return render(request, 'core/student_results.html', context)
        
    except Student.DoesNotExist:
        messages.error(request, 'Профиль студента не найден')
        return redirect('dashboard')
    except Exception as e:
        messages.error(request, f'Ошибка загрузки результатов: {str(e)}')
        return redirect('dashboard')

@login_required
def student_courses(request):
    """Курсы студента - только зачисленные курсы"""
    if not hasattr(request.user, 'student') or not (request.user.is_admin or request.user.is_instructor):
        return HttpResponseForbidden("Доступ только для студентов")
    
    try:
        # Безопасно получаем зачисления
        enrollments = Enrollment.objects.filter(student__user=request.user)
        
        # Собираем курсы с обработкой ошибок UUID
        enrolled_courses = []
        for enrollment in enrollments:
            try:
                # Пробуем получить курс
                if enrollment.course:
                    enrolled_courses.append(enrollment.course)
            except (ValueError, AttributeError) as e:
                # Пропускаем курсы с некорректными UUID
                continue
        
        return render(request, 'core/student_courses.html', {
            'courses': enrolled_courses,
            'page_name': 'Мои курсы',
            'active_section': 'my_courses',
            'is_student': True,
            'show_enrollment_status': True,
        })
        
    except Exception as e:
        # В случае ошибки показываем пустой список
        return render(request, 'core/student_courses.html', {
            'courses': [],
            'page_name': 'Мои курсы',
            'active_section': 'my_courses',
            'is_student': True,
            'error': f"Ошибка загрузки курсов: {str(e)}",
        })

@login_required
def student_tests(request):
    """Тесты студента - только по зачисленным курсам"""
    if not hasattr(request.user, 'student') or not (request.user.is_admin or request.user.is_instructor):
        return HttpResponseForbidden("Доступ только для студентов")
    
    try:
        # Получаем зачисления студента
        enrollments = Enrollment.objects.filter(student__user=request.user)
        
        # Собираем ID курсов с обработкой ошибок
        course_ids = []
        for enrollment in enrollments:
            try:
                if enrollment.course and enrollment.course.course_id:
                    course_ids.append(enrollment.course.course_id)
            except (ValueError, AttributeError):
                continue
        
        # Получаем тесты только по зачисленным курсам
        if course_ids:
            tests = Test.objects.filter(module__course__course_id__in=course_ids)
        else:
            tests = Test.objects.none()
        
        return render(request, 'core/public_test_list.html', {
            'tests': tests,
            'page_name': 'Доступные тесты',
            'active_section': 'my_tests',
            'is_student': True,
        })
        
    except Exception as e:
        return render(request, 'core/public_test_list.html', {
            'tests': [],
            'page_name': 'Доступные тесты',
            'active_section': 'my_tests',
            'is_student': True,
            'error': f"Ошибка загрузки тестов: {str(e)}",
        })

@login_required
def instructor_courses(request):
    """Курсы преподавателя"""
    if not hasattr(request.user, 'instructor'):
        return HttpResponseForbidden("Доступ только для преподавателей")
    
    # Исправленный запрос
    courses = Course.objects.filter(instructor__user=request.user)
    
    return render(request, 'core/course_list.html', {
        'courses': courses,
        'page_name': 'Мои курсы (преподавание)',
        'active_section': 'my_courses_teaching',
        'is_instructor_view': True,
    })

@login_required
@admin_required
def user_management(request):
    """Управление пользователями - только для администраторов"""
    
    # Получаем всех пользователей
    users = CustomUser.objects.all().order_by('-date_joined')
    
    # Статистика по ролям
    role_stats = {
        'total': users.count(),
        'student': users.filter(role='student').count(),
        'instructor': users.filter(role='instructor').count(), 
        'admin': users.filter(role='admin').count(),
    }
    
    # Обработка фильтров и поиска
    role_filter = request.GET.get('role', '')
    search_query = request.GET.get('search', '')
    
    if role_filter:
        users = users.filter(role=role_filter)
    
    if search_query:
        users = users.filter(
            Q(username__icontains=search_query) |
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query)
        )
    
    # Обработка действий (смена роли, активация/деактивация, удаление)
    if request.method == 'POST':
        user_id = request.POST.get('user_id')
        action = request.POST.get('action')
        
        try:
            user = CustomUser.objects.get(id=user_id)
            
            if action == 'change_role':
                new_role = request.POST.get('new_role')
                if new_role in ['student', 'instructor', 'admin']:
                    user.role = new_role
                    user.save()
                    messages.success(request, f'Роль пользователя {user.username} изменена на {user.get_role_display()}')
            
            elif action == 'toggle_active':
                user.is_active = not user.is_active
                user.save()
                status = "активирован" if user.is_active else "деактивирован"
                messages.success(request, f'Пользователь {user.username} {status}')
            
            elif action == 'delete_user' and user != request.user:
                username = user.username
                user.delete()
                messages.success(request, f'Пользователь {username} удален')
            
            return redirect('user_management')
            
        except CustomUser.DoesNotExist:
            messages.error(request, 'Пользователь не найден')
        except Exception as e:
            messages.error(request, f'Ошибка: {str(e)}')
    
    context = {
        'users': users,
        'role_stats': role_stats,
        'role_filter': role_filter,
        'search_query': search_query,
        'ROLE_CHOICES': CustomUser.ROLE_CHOICES,
        'page_name': 'Управление пользователями',
        'active_section': 'user_management',
    }
    
    return render(request, 'core/user_management.html', context)

@login_required
@admin_required
def system_reports(request):
    """Системные отчеты - только для администраторов"""
    # Основная статистика системы
    total_users = CustomUser.objects.count()
    total_students = CustomUser.objects.filter(role='student').count()
    total_instructors = CustomUser.objects.filter(role='instructor').count()
    total_admins = CustomUser.objects.filter(role='admin').count()
    
    total_courses = Course.objects.count()
    active_courses = Course.objects.filter(status='active').count()
    total_modules = Module.objects.count()
    total_tests = Test.objects.count()
    
    total_submissions = Submission.objects.count()
    pending_submissions = Submission.objects.filter(status='submitted').count()
    graded_submissions = Submission.objects.filter(status='graded').count()
    
    # Статистика по отчетам
    total_reports = Report.objects.count()
    today_reports = Report.objects.filter(generated_at__date=datetime.now().date()).count()
    pdf_reports = Report.objects.filter(format='pdf').count()
    excel_reports = Report.objects.filter(format='xlsx').count()
    
    # Последние системные действия
    recent_reports = Report.objects.all().order_by('-generated_at')[:10]
    
    context = {
        # Статистика пользователей
        'total_users': total_users,
        'total_students': total_students,
        'total_instructors': total_instructors,
        'total_admins': total_admins,
        
        # Статистика контента
        'total_courses': total_courses,
        'active_courses': active_courses,
        'total_modules': total_modules,
        'total_tests': total_tests,
        
        # Статистика активности
        'total_submissions': total_submissions,
        'pending_submissions': pending_submissions,
        'graded_submissions': graded_submissions,
        
        # Статистика отчетов
        'total_reports': total_reports,
        'today_reports': today_reports,
        'pdf_reports': pdf_reports,
        'excel_reports': excel_reports,
        
        # Дополнительные данные
        'recent_reports': recent_reports,
        'page_name': 'Системные отчеты',
        'active_section': 'system_reports',
    }
    
    return render(request, 'core/system_reports.html', context)

def _calculate_attempts_left(student, test):
    """Рассчитывает количество оставшихся попыток для студента"""
    try:
        # Получаем количество уже сделанных попыток
        attempts_used = Submission.objects.filter(
            student=student,
            test=test
        ).count()
        
        # Рассчитываем оставшиеся попытки
        attempts_left = test.attempts_allowed - attempts_used
        return max(0, attempts_left)  # Не может быть отрицательным
        
    except Exception as e:
        # В случае ошибки возвращаем 1 попытку по умолчанию
        return 1

def _get_average_score(test):
    """Получает средний балл по тесту"""
    try:
        from django.db.models import Avg
        avg_score = Result.objects.filter(
            submission__test=test
        ).aggregate(avg_score=Avg('score'))['avg_score']
        
        return round(avg_score) if avg_score else 0
    except:
        return 0

def _get_completion_stats(test):
    """Получает статистику прохождения теста"""
    try:
        total_enrollments = Enrollment.objects.filter(
            course=test.module.course
        ).count()
        
        completed_submissions = Submission.objects.filter(
            test=test,
            status__in=['submitted', 'graded']
        ).count()
        
        pending_submissions = Submission.objects.filter(
            test=test,
            status='pending'
        ).count()
        
        return {
            'total': total_enrollments,
            'completed': completed_submissions,
            'in_progress': pending_submissions,
            'not_started': total_enrollments - completed_submissions - pending_submissions
        }
    except:
        return {
            'total': 0,
            'completed': 0,
            'in_progress': 0,
            'not_started': 0
        }

def _handle_student_submission(request, test):
    """Обрабатывает отправку теста студентом"""
    try:
        from django.utils import timezone
        import json
        
        # Собираем ответы из формы
        answers = {}
        for key, value in request.POST.items():
            if key.startswith('question_'):
                answers[key] = value
        
        # Создаем запись отправки
        submission = Submission.objects.create(
            student=request.user.student,
            test=test,
            answer_data=json.dumps(answers),
            attempt_number=1,  # Упрощенная логика
            status='submitted'
        )
        
        # Если тест автоматический, сразу создаем результат
        if test.test_type == 'auto':
            score = _calculate_auto_score(test, answers)
            Result.objects.create(
                submission=submission,
                instructor=test.module.course.instructor,
                score=score,
                feedback="Автоматическая проверка"
            )
            submission.status = 'graded'
            submission.save()
        
        messages.success(request, f"Тест '{test.title}' успешно отправлен!")
        return redirect('test_detail', pk=test.test_id)
        
    except Exception as e:
        messages.error(request, f"Ошибка при отправке теста: {str(e)}")
        return redirect('test_take', pk=test.test_id)

def _calculate_auto_score(test, answers):
    """Рассчитывает балл для автоматического теста"""
    questions = Question.objects.filter(test=test)
    total_score = 0
    max_possible = sum(question.weight for question in questions)
    
    for question in questions:
        answer_key = f'question_{question.question_id}'
        user_answer = answers.get(answer_key, '').strip()
        
        if user_answer:
            # Простая логика: за любой ответ даем часть баллов
            # В реальной системе здесь была бы сложная логика проверки
            question_score = min(question.weight, 5)  # Макс 5 баллов за вопрос
            total_score += question_score
    
    # Масштабируем до максимального балла теста
    scaled_score = int((total_score / max_possible) * test.max_score) if max_possible > 0 else 0
    return min(scaled_score, test.max_score)

@learning_access_required
def learning_catalog(request):
    """Каталог тем для обучения - доступен всем авторизованным пользователям"""
    topics = LearningTopic.objects.filter(is_active=True).prefetch_related('lessons')
    
    # Для студентов показываем прогресс
    student_progress = None
    if request.user.is_authenticated and hasattr(request.user, 'student'):
        student_progress = StudentProgress.objects.filter(
            student=request.user.student
        ).select_related('lesson')
    
    # Для преподавателей и администраторов показываем дополнительную информацию
    instructor_courses = None
    if request.user.is_instructor() or request.user.is_admin():
        if hasattr(request.user, 'instructor'):
            instructor_courses = Course.objects.filter(instructor=request.user.instructor)
    
    context = {
        'topics': topics,
        'student_progress': student_progress,
        'instructor_courses': instructor_courses,
        'page_name': 'Каталог обучения',
        'active_section': 'learning',
    }
    return render(request, 'core/learning_catalog.html', context)

@learning_access_required
def learning_topic_detail(request, topic_id):
    """Детальная страница темы обучения"""
    topic = get_object_or_404(LearningTopic, topic_id=topic_id, is_active=True)
    lessons = topic.lessons.filter(is_published=True).order_by('position')
    
    # Проверка доступа для студентов
    if request.user.is_student():
        # Студенты имеют доступ ко всем активным темам
        student = request.user.student
        progress_data = {}
        
        for lesson in lessons:
            try:
                progress = StudentProgress.objects.get(student=student, lesson=lesson)
                progress_data[lesson.lesson_id] = progress
            except StudentProgress.DoesNotExist:
                progress_data[lesson.lesson_id] = None
        
        # Расчет общего прогресса
        total_lessons = lessons.count()
        completed_lessons = StudentProgress.objects.filter(
            student=student, 
            lesson__topic=topic,
            completed=True
        ).count()
        
        progress_percent = (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0
        
        context = {
            'topic': topic,
            'lessons': lessons,
            'progress_data': progress_data,
            'progress_percent': progress_percent,
            'completed_lessons': completed_lessons,
            'total_lessons': total_lessons,
            'page_name': f'Обучение: {topic.title}',
            'active_section': 'learning',
        }
    
    # Для преподавателей и администраторов
    else:
        context = {
            'topic': topic,
            'lessons': lessons,
            'page_name': f'Обучение: {topic.title}',
            'active_section': 'learning',
            'is_instructor_view': True,
        }
    
    return render(request, 'core/learning_topic_detail.html', context)

@learning_access_required
def lesson_detail(request, lesson_id):
    """Страница урока"""
    lesson = get_object_or_404(Lesson, lesson_id=lesson_id, is_published=True)
    
    # Проверка, что урок принадлежит активной теме
    if not lesson.topic.is_active:
        return HttpResponseForbidden("Тема обучения не активна")
    
    # Для студентов
    if request.user.is_student():
        student = request.user.student
        
        # Получаем или создаем запись прогресса
        progress, created = StudentProgress.objects.get_or_create(
            student=student,
            lesson=lesson,
            defaults={'time_spent_minutes': 0}
        )
        
        # Получаем соседние уроки для навигации
        previous_lesson = Lesson.objects.filter(
            topic=lesson.topic,
            position__lt=lesson.position,
            is_published=True
        ).order_by('-position').first()
        
        next_lesson = Lesson.objects.filter(
            topic=lesson.topic,
            position__gt=lesson.position,
            is_published=True
        ).order_by('position').first()
        
        context = {
            'lesson': lesson,
            'progress': progress,
            'previous_lesson': previous_lesson,
            'next_lesson': next_lesson,
            'page_name': lesson.title,
            'active_section': 'learning',
        }
    
    # Для преподавателей и администраторов
    else:
        # Получаем соседние уроки для навигации
        previous_lesson = Lesson.objects.filter(
            topic=lesson.topic,
            position__lt=lesson.position,
            is_published=True
        ).order_by('-position').first()
        
        next_lesson = Lesson.objects.filter(
            topic=lesson.topic,
            position__gt=lesson.position,
            is_published=True
        ).order_by('position').first()
        
        context = {
            'lesson': lesson,
            'previous_lesson': previous_lesson,
            'next_lesson': next_lesson,
            'page_name': lesson.title,
            'active_section': 'learning',
            'is_instructor_view': True,
        }
    
    return render(request, 'core/lesson_detail.html', context)

@login_required
@student_required
def mark_lesson_completed(request, lesson_id):
    """Отметить урок как завершенный"""
    if request.method == 'POST':
        lesson = get_object_or_404(Lesson, lesson_id=lesson_id)
        student = request.user.student
        
        progress, created = StudentProgress.objects.get_or_create(
            student=student,
            lesson=lesson
        )
        
        if not progress.completed:
            progress.completed = True
            progress.completed_at = timezone.now()
            progress.save()
            
            messages.success(request, f'Урок "{lesson.title}" отмечен как завершенный!')
        else:
            messages.info(request, f'Урок "{lesson.title}" уже был завершен ранее.')
    
    return redirect('lesson_detail', lesson_id=lesson_id)

@login_required
@student_required
def update_lesson_time(request, lesson_id):
    """Обновить время, проведенное на уроке"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            time_spent = data.get('time_spent', 0)
            
            lesson = get_object_or_404(Lesson, lesson_id=lesson_id)
            student = request.user.student
            
            progress, created = StudentProgress.objects.get_or_create(
                student=student,
                lesson=lesson
            )
            
            progress.time_spent_minutes += time_spent
            progress.save()
            
            return JsonResponse({'status': 'success', 'total_time': progress.time_spent_minutes})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    
    return JsonResponse({'status': 'error', 'message': 'Invalid request'})

@login_required
def learning_progress(request):
    """Страница прогресса обучения"""
    # Студенты видят свой прогресс
    if request.user.is_student() and hasattr(request.user, 'student'):
        student = request.user.student
        progress_records = StudentProgress.objects.filter(
            student=student
        ).select_related('lesson', 'lesson__topic').order_by('-completed_at')
        
        # Статистика
        total_lessons = Lesson.objects.filter(is_published=True).count()
        completed_lessons = progress_records.filter(completed=True).count()
        total_time_spent = progress_records.aggregate(Sum('time_spent_minutes'))['time_spent_minutes__sum'] or 0
        
        # Общий прогресс в процентах
        overall_progress = (completed_lessons / total_lessons * 100) if total_lessons > 0 else 0
        
        # Прогресс по темам
        topics_progress = []
        topics = LearningTopic.objects.filter(is_active=True).prefetch_related('lessons')
        
        for topic in topics:
            topic_lessons = topic.lessons.filter(is_published=True)
            completed_topic_lessons = progress_records.filter(
                lesson__in=topic_lessons, 
                completed=True
            ).count()
            
            # Правильный расчет процента прогресса
            progress_percent = (completed_topic_lessons / topic_lessons.count() * 100) if topic_lessons.count() > 0 else 0
            
            topics_progress.append({
                'topic': topic,
                'completed': completed_topic_lessons,
                'total': topic_lessons.count(),
                'progress': progress_percent  # Теперь это число от 0 до 100
            })
        
        context = {
            'progress_records': progress_records,
            'total_lessons': total_lessons,
            'completed_lessons': completed_lessons,
            'total_time_spent': total_time_spent,
            'overall_progress': overall_progress,  # Добавляем общий прогресс
            'topics_progress': topics_progress,
            'page_name': 'Мой прогресс обучения',
            'active_section': 'progress',
        }
        
        return render(request, 'core/learning_progress.html', context)
    
    # Преподаватели видят прогресс студентов своих курсов
    elif request.user.is_instructor() and hasattr(request.user, 'instructor'):
        instructor = request.user.instructor
        instructor_courses = Course.objects.filter(instructor=instructor)
        
        # Получаем всех студентов, зачисленных на курсы преподавателя
        enrollments = Enrollment.objects.filter(course__in=instructor_courses).select_related('student', 'student__user', 'course')

        # Статистика по студентам
        students_progress = []
        max_completed_lessons = 0
        total_completed_lessons = 0
        
        for enrollment in enrollments:
            student = enrollment.student
            progress_records = StudentProgress.objects.filter(
                student=student
            ).select_related('lesson', 'lesson__topic')
            
            completed_lessons = progress_records.filter(completed=True).count()
            total_time_spent = progress_records.aggregate(Sum('time_spent_minutes'))['time_spent_minutes__sum'] or 0
            
            # Обновляем статистику
            max_completed_lessons = max(max_completed_lessons, completed_lessons)
            total_completed_lessons += completed_lessons
            
            students_progress.append({
                'student': student,
                'course': enrollment.course,
                'completed_lessons': completed_lessons,
                'total_time_spent': total_time_spent,
                'enrollment_date': enrollment.enrollment_date,
            })
        
        # Рассчитываем средний прогресс
        total_lessons = Lesson.objects.filter(is_published=True).count()
        avg_progress = (total_completed_lessons / (len(students_progress) * total_lessons * 100)) if students_progress and total_lessons > 0 else 0
        
        context = {
            'students_progress': students_progress,
            'instructor_courses': instructor_courses,
            'max_completed_lessons': max_completed_lessons,
            'avg_progress': avg_progress,
            'page_name': 'Прогресс студентов',
            'active_section': 'progress',
            'is_instructor_view': True,
        }
        
        return render(request, 'core/instructor_progress.html', context)
    
    # Администраторы видят общую статистику
    elif request.user.is_admin():
        # Общая статистика по системе
        total_students = Student.objects.count()
        total_topics = LearningTopic.objects.filter(is_active=True).count()
        total_lessons = Lesson.objects.filter(is_published=True).count()
        
        # Прогресс всех студентов
        all_progress = StudentProgress.objects.select_related('student', 'lesson', 'lesson__topic')
        total_completed_lessons = all_progress.filter(completed=True).count()
        
        # Правильный расчет среднего процента завершения
        if total_students > 0 and total_lessons > 0:
            avg_completion_rate = (total_completed_lessons / (total_students * total_lessons)) * 100
        else:
            avg_completion_rate = 0
        
        # Статистика по темам
        topics_stats = []
        topics = LearningTopic.objects.filter(is_active=True).prefetch_related('lessons')
        
        for topic in topics:
            topic_lessons = topic.lessons.filter(is_published=True)
            topic_progress = all_progress.filter(lesson__in=topic_lessons, completed=True)
            completed_count = topic_progress.count()
            
            # Правильный расчет процента завершения темы
            if total_students > 0 and topic_lessons.count() > 0:
                completion_rate = (completed_count / (total_students * topic_lessons.count())) * 100
            else:
                completion_rate = 0
            
            topics_stats.append({
                'topic': topic,
                'total_lessons': topic_lessons.count(),
                'completed_count': completed_count,
                'completion_rate': completion_rate,  # Теперь это правильный процент
            })
        
        context = {
            'total_students': total_students,
            'total_topics': total_topics,
            'total_lessons': total_lessons,
            'total_completed_lessons': total_completed_lessons,
            'avg_completion_rate': avg_completion_rate,
            'topics_stats': topics_stats,
            'page_name': 'Системная статистика обучения',
            'active_section': 'progress',
            'is_admin_view': True,
        }
        
        return render(request, 'core/admin_learning_stats.html', context)
    
    else:
        messages.error(request, 'Эта страница доступна только студентам, преподавателям и администраторам')
        return redirect('dashboard')

def university_info(request):
    """Страница со сведениями об Университете"""
    
    # Список разделов с официального сайта МУИВ
    sections = [
        {
            'title': 'Основные сведения',
            'url': 'https://www.muiv.ru/sveden/common/',
            'description': 'Основная информация об университете, учредители, контакты'
        },
        {
            'title': 'Структура и органы управления',
            'url': 'https://www.muiv.ru/sveden/struct/',
            'description': 'Организационная структура университета'
        },
        {
            'title': 'Документы',
            'url': 'https://www.muiv.ru/sveden/document/',
            'description': 'Устав, лицензия, свидетельство об аккредитации'
        },
        {
            'title': 'Образование',
            'url': 'https://www.muiv.ru/sveden/education/',
            'description': 'Образовательные программы, учебные планы'
        },
        {
            'title': 'Образовательные стандарты',
            'url': 'https://www.muiv.ru/sveden/standarts/',
            'description': 'Федеральные государственные образовательные стандарты'
        },
        {
            'title': 'Руководство. Педагогический состав',
            'url': 'https://www.muiv.ru/sveden/employees/',
            'description': 'Информация о руководстве и преподавателях'
        },
        {
            'title': 'Материально-техническое обеспечение',
            'url': 'https://www.muiv.ru/sveden/objects/',
            'description': 'Информация о материальной базе университета'
        },
        {
            'title': 'Стипендии и иные виды материальной поддержки',
            'url': 'https://www.muiv.ru/sveden/grants/',
            'description': 'Информация о стипендиях и поддержке студентов'
        },
        {
            'title': 'Платные образовательные услуги',
            'url': 'https://www.muiv.ru/sveden/paid_edu/',
            'description': 'Порядок оказания платных образовательных услуг'
        },
        {
            'title': 'Финансово-хозяйственная деятельность',
            'url': 'https://www.muiv.ru/sveden/finance/',
            'description': 'Информация о финансовой деятельности университета'
        },
        {
            'title': 'Вакантные места для приема (перевода)',
            'url': 'https://www.muiv.ru/sveden/vacant/',
            'description': 'Информация о вакантных местах для студентов'
        },
        {
            'title': 'Доступная среда',
            'url': 'https://www.muiv.ru/sveden/inclusive/',
            'description': 'Информация для лиц с ограниченными возможностями здоровья'
        },
        {
            'title': 'Международное сотрудничество',
            'url': 'https://www.muiv.ru/sveden/international/',
            'description': 'Информация о международных связях университета'
        }
    ]
    
    context = {
        'sections': sections,
        'university_name': 'Университет «Московский университет имени С.Ю. Витте»',
        'official_site': 'https://www.muiv.ru/',
        'sveden_site': 'https://www.muiv.ru/sveden/'
    }
    
    return render(request, 'core/university_info.html', context)