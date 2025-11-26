from django.urls import path
from . import views

urlpatterns = [
    # Публичные страницы
    path("", views.public_home, name="public_home"),
    path("about/", views.about_page, name="about"),
    path("contact/", views.contact_page, name="contact"),
    path("faq/", views.faq_page, name="faq"),
    path("courses/", views.public_course_list, name="public_course_list"),
    path("courses/<str:pk>/", views.public_course_detail, name="public_course_detail"),
    path("modules/", views.public_module_list, name="public_module_list"),
    path("modules/<str:pk>/", views.public_module_detail, name="public_module_detail"),
    path("tests/", views.public_test_list, name="public_test_list"),
    path("tests/<str:pk>/", views.public_test_detail, name="public_test_detail"),

    # Защищённые маршруты
    path("dashboard/", views.dashboard, name="dashboard"),
    
    # Управление курсами
    path("manage/courses/", views.course_list, name="course_list"),
    path("manage/courses/create/", views.course_create, name="course_create"),
    path("manage/courses/<str:pk>/edit/", views.course_edit, name="course_edit"),
    path("manage/courses/<str:pk>/delete/", views.course_delete, name="course_delete"),
    
    # Управление модулями
    path("manage/modules/", views.module_list, name="module_list"),
    path("manage/modules/create/", views.module_create, name="module_create"),
    path("manage/modules/<str:pk>/", views.module_detail, name="module_detail"),
    path("manage/modules/<str:pk>/edit/", views.module_edit, name="module_edit"),
    path("manage/modules/<str:pk>/delete/", views.module_delete, name="module_delete"),
    
    # Управление тестами
    path("manage/tests/", views.test_list, name="test_list"),
    path("manage/tests/create/", views.test_create, name="test_create"),
    path("manage/tests/<str:pk>/", views.test_detail, name="test_detail"),
    path("manage/tests/<str:pk>/edit/", views.test_edit, name="test_edit"),
    path("manage/tests/<str:pk>/delete/", views.test_delete, name="test_delete"),
    path("manage/tests/<str:pk>/take/", views.test_take, name="test_take"),
    
    # Результаты
    path("manage/results/", views.result_list, name="result_list"),
    path("manage/results/create/", views.result_create, name="result_create"),
    path("manage/results/<str:pk>/edit/", views.result_edit, name="result_edit"),
    path("manage/results/<str:pk>/delete/", views.result_delete, name="result_delete"),
    
    # Аккаунты
    path("accounts/signup/", views.signup, name="signup"),
    
    # Проверка работ
    path("submissions/pending/", views.submissions_pending, name="submissions_pending"),
    path("submissions/<str:submission_id>/grade/", views.grade_submission, name="grade_submission"),
    
    # Отчёты
    path("reports/", views.report_list, name="report_list"),
    path("reports/create/", views.report_create, name="report_create"),
    path("reports/<str:report_id>/download/", views.report_download, name="report_download"),
    path("reports/<str:report_id>/delete/", views.report_delete, name="report_delete"),
    path("reports/course/<str:course_id>/generate/<str:fmt>/", views.generate_course_report, name="generate_course_report"),
    
    # Загрузки
    path("uploads/submission/<str:submission_id>/upload/", views.upload_submission_file, name="upload_submission_file"),

    # Обучение
    path("learning/", views.learning_catalog, name="learning_catalog"),
    path("learning/topic/<str:topic_id>/", views.learning_topic_detail, name="learning_topic_detail"),
    path("learning/lesson/<str:lesson_id>/", views.lesson_detail, name="lesson_detail"),
    path("learning/lesson/<str:lesson_id>/complete/", views.mark_lesson_completed, name="mark_lesson_completed"),
    path("learning/lesson/<str:lesson_id>/update-time/", views.update_lesson_time, name="update_lesson_time"),
    path("learning/progress/", views.learning_progress, name="learning_progress"),

    # Новые маршруты для дополнительной функциональности
    path("student/results/", views.student_results, name="student_results"),
    path("student/courses/", views.student_courses, name="student_courses"),
    path("student/tests/", views.student_tests, name="student_tests"),
    
    path("instructor/courses/", views.instructor_courses, name="instructor_courses"),
    path("system/users/", views.user_management, name="user_management"),
    path("system/reports/", views.system_reports, name="system_reports"),
    path('system/users/', views.user_management, name='user_management'),
    path('system/users/create/', views.create_user, name='create_user'),

    path('university-info/', views.university_info, name='university_info'),
    
]