from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.text import Truncator
from .models import *

# Кастомная конфигурация админ-сайта
admin.site.site_header = "Discrete Math EDU - Администрирование"
admin.site.site_title = "Discrete Math EDU"
admin.site.index_title = "Управление образовательной платформой"

# Inline для связанных моделей
class StudentInline(admin.StackedInline):
    model = Student
    can_delete = False
    verbose_name_plural = 'Доп. информация студента'
    fields = ('student_id', 'enrollment_year', 'group')
    readonly_fields = ('student_id',)

class InstructorInline(admin.StackedInline):
    model = Instructor
    can_delete = False
    verbose_name_plural = 'Доп. информация преподавателя'
    fields = ('instructor_id', 'academic_degree', 'position')
    readonly_fields = ('instructor_id',)

class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 1
    fields = ('text', 'is_correct', 'position')
    ordering = ('position',)

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    fields = ('text', 'question_type', 'weight', 'correct_answer')
    readonly_fields = ('question_id',)

class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 1
    fields = ('title', 'lesson_type', 'duration_minutes', 'position', 'is_published')
    ordering = ('position',)

class LearningPathInline(admin.TabularInline):
    model = LearningPath
    extra = 1
    fields = ('course', 'position')
    ordering = ('position',)

# Кастомные Admin классы
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'role', 'is_staff', 'is_active', 'date_joined')
    list_filter = ('role', 'is_staff', 'is_active', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name', 'phone', 'department')
    ordering = ('-date_joined',)
    readonly_fields = ('last_login', 'date_joined')
    
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительная информация', {
            'fields': ('role', 'phone', 'department')
        }),
    )
    
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Дополнительная информация', {
            'fields': ('role', 'phone', 'department')
        }),
    )
    
    actions = ['activate_users', 'deactivate_users', 'make_instructors', 'make_students']
    
    def activate_users(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} пользователей активировано')
    activate_users.short_description = "Активировать выбранных пользователей"
    
    def deactivate_users(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} пользователей деактивировано')
    deactivate_users.short_description = "Деактивировать выбранных пользователей"
    
    def make_instructors(self, request, queryset):
        updated = queryset.update(role='instructor')
        self.message_user(request, f'{updated} пользователей назначены преподавателями')
    make_instructors.short_description = "Назначить преподавателями"
    
    def make_students(self, request, queryset):
        updated = queryset.update(role='student')
        self.message_user(request, f'{updated} пользователей назначены студентами')
    make_students.short_description = "Назначить студентами"

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('student_id', 'user_info', 'enrollment_year', 'group', 'user_status')
    list_filter = ('enrollment_year', 'group', 'user__is_active')
    search_fields = ('student_id', 'user__username', 'user__first_name', 'user__last_name', 'user__email')
    raw_id_fields = ('user',)
    readonly_fields = ('student_id',)
    ordering = ('-enrollment_year', 'student_id')
    
    fieldsets = (
        (None, {
            'fields': ('student_id', 'user', 'enrollment_year', 'group')
        }),
    )
    
    def user_info(self, obj):
        return f"{obj.user.get_full_name()} ({obj.user.username})"
    user_info.short_description = 'Пользователь'
    
    def user_status(self, obj):
        if obj.user.is_active:
            return format_html('<span style="color: green;">●</span> Активен')
        return format_html('<span style="color: red;">●</span> Неактивен')
    user_status.short_description = 'Статус'

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('instructor_id', 'user_info', 'academic_degree', 'position', 'courses_count', 'user_status')
    list_filter = ('academic_degree', 'position', 'user__is_active')
    search_fields = ('instructor_id', 'user__username', 'user__first_name', 'user__last_name', 'user__email')
    raw_id_fields = ('user',)
    readonly_fields = ('instructor_id', 'courses_count')
    ordering = ('instructor_id',)
    
    fieldsets = (
        (None, {
            'fields': ('instructor_id', 'user', 'academic_degree', 'position')
        }),
    )
    
    def user_info(self, obj):
        return f"{obj.user.get_full_name()} ({obj.user.username})"
    user_info.short_description = 'Пользователь'
    
    def courses_count(self, obj):
        count = Course.objects.filter(instructor=obj).count()
        url = reverse('admin:core_course_changelist') + f'?instructor__id__exact={obj.id}'
        return format_html('<a href="{}">{} курсов</a>', url, count)
    courses_count.short_description = 'Курсы'
    
    def user_status(self, obj):
        if obj.user.is_active:
            return format_html('<span style="color: green;">●</span> Активен')
        return format_html('<span style="color: red;">●</span> Неактивен')
    user_status.short_description = 'Статус'

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_id', 'title', 'instructor', 'start_date', 'end_date', 'status', 'credits', 'modules_count', 'students_count')
    list_filter = ('status', 'start_date', 'end_date', 'instructor')
    search_fields = ('course_id', 'title', 'description', 'instructor__user__first_name', 'instructor__user__last_name')
    raw_id_fields = ('instructor',)
    date_hierarchy = 'start_date'
    readonly_fields = ('course_id', 'modules_count', 'students_count')
    ordering = ('-start_date', 'title')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('course_id', 'title', 'description', 'instructor')
        }),
        ('Даты и параметры', {
            'fields': ('start_date', 'end_date', 'credits', 'status')
        }),
        ('Статистика', {
            'fields': ('modules_count', 'students_count'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [LearningPathInline]
    
    actions = ['activate_courses', 'deactivate_courses', 'mark_completed']
    
    def modules_count(self, obj):
        count = Module.objects.filter(course=obj).count()
        url = reverse('admin:core_module_changelist') + f'?course__id__exact={obj.course_id}'
        return format_html('<a href="{}">{} модулей</a>', url, count)
    modules_count.short_description = 'Модули'
    
    def students_count(self, obj):
        count = Enrollment.objects.filter(course=obj).count()
        url = reverse('admin:core_enrollment_changelist') + f'?course__id__exact={obj.course_id}'
        return format_html('<a href="{}">{} студентов</a>', url, count)
    students_count.short_description = 'Студенты'
    
    def activate_courses(self, request, queryset):
        updated = queryset.update(status='active')
        self.message_user(request, f'{updated} курсов активировано')
    activate_courses.short_description = "Активировать выбранные курсы"
    
    def deactivate_courses(self, request, queryset):
        updated = queryset.update(status='inactive')
        self.message_user(request, f'{updated} курсов деактивировано')
    deactivate_courses.short_description = "Деактивировать выбранные курсы"
    
    def mark_completed(self, request, queryset):
        updated = queryset.update(status='completed')
        self.message_user(request, f'{updated} курсов отмечены как завершенные')
    mark_completed.short_description = "Отметить как завершенные"

@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ('module_id', 'title', 'course', 'position', 'release_date', 'estimated_duration', 'is_mandatory', 'tests_count')
    list_filter = ('is_mandatory', 'release_date', 'course')
    search_fields = ('module_id', 'title', 'description', 'course__title')
    raw_id_fields = ('course',)
    readonly_fields = ('module_id', 'tests_count')
    ordering = ('course', 'position')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('module_id', 'title', 'description', 'course', 'position')
        }),
        ('Дополнительные параметры', {
            'fields': ('release_date', 'estimated_duration', 'is_mandatory')
        }),
        ('Статистика', {
            'fields': ('tests_count',),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [QuestionInline]
    
    actions = ['toggle_mandatory']
    
    def tests_count(self, obj):
        count = Test.objects.filter(module=obj).count()
        url = reverse('admin:core_test_changelist') + f'?module__id__exact={obj.module_id}'
        return format_html('<a href="{}">{} тестов</a>', url, count)
    tests_count.short_description = 'Тесты'
    
    def toggle_mandatory(self, request, queryset):
        for obj in queryset:
            obj.is_mandatory = not obj.is_mandatory
            obj.save()
        self.message_user(request, f'Обязательность {queryset.count()} модулей изменена')
    toggle_mandatory.short_description = "Изменить обязательность"

@admin.register(Test)
class TestAdmin(admin.ModelAdmin):
    list_display = ('test_id', 'title', 'module', 'test_type', 'max_score', 'duration', 'attempts_allowed', 'passing_score', 'questions_count', 'submissions_count')
    list_filter = ('test_type', 'module__course', 'module')
    search_fields = ('test_id', 'title', 'module__title', 'module__course__title')
    raw_id_fields = ('module',)
    readonly_fields = ('test_id', 'questions_count', 'submissions_count')
    ordering = ('module', 'title')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('test_id', 'title', 'module', 'test_type')
        }),
        ('Параметры тестирования', {
            'fields': ('max_score', 'duration', 'attempts_allowed', 'passing_score')
        }),
        ('Статистика', {
            'fields': ('questions_count', 'submissions_count'),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [QuestionInline]
    
    def questions_count(self, obj):
        count = Question.objects.filter(test=obj).count()
        url = reverse('admin:core_question_changelist') + f'?test__id__exact={obj.test_id}'
        return format_html('<a href="{}">{} вопросов</a>', url, count)
    questions_count.short_description = 'Вопросы'
    
    def submissions_count(self, obj):
        count = Submission.objects.filter(test=obj).count()
        url = reverse('admin:core_submission_changelist') + f'?test__id__exact={obj.test_id}'
        return format_html('<a href="{}">{} отправок</a>', url, count)
    submissions_count.short_description = 'Отправки'

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question_id', 'truncated_text', 'test', 'question_type', 'weight', 'choices_count', 'has_correct_answer')
    list_filter = ('question_type', 'test', 'test__module__course')
    search_fields = ('question_id', 'text', 'test__title', 'correct_answer')
    raw_id_fields = ('test',)
    readonly_fields = ('question_id', 'choices_count')
    ordering = ('test', 'weight')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('question_id', 'text', 'test', 'question_type', 'weight')
        }),
        ('Правильный ответ', {
            'fields': ('correct_answer',),
            'description': 'Для вопросов с текстовым ответом'
        }),
        ('Статистика', {
            'fields': ('choices_count',),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [ChoiceInline]
    
    def truncated_text(self, obj):
        return Truncator(obj.text).chars(80)
    truncated_text.short_description = 'Текст вопроса'
    
    def choices_count(self, obj):
        count = Choice.objects.filter(question=obj).count()
        return f"{count} вариантов"
    choices_count.short_description = 'Варианты ответа'
    
    def has_correct_answer(self, obj):
        if obj.correct_answer:
            return format_html('<span style="color: green;">V</span>')
        elif obj.question_type == 'multiple_choice' and obj.choices.filter(is_correct=True).exists():
            return format_html('<span style="color: green;">V</span>')
        return format_html('<span style="color: orange;">(!)</span>')
    has_correct_answer.short_description = 'Правильный ответ'
    has_correct_answer.boolean = True

@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ('choice_id', 'truncated_text', 'question', 'is_correct', 'position')
    list_filter = ('is_correct', 'question__test', 'question__question_type')
    search_fields = ('choice_id', 'text', 'question__text')
    raw_id_fields = ('question',)
    readonly_fields = ('choice_id',)
    ordering = ('question', 'position')
    
    fieldsets = (
        (None, {
            'fields': ('choice_id', 'question', 'text', 'is_correct', 'position')
        }),
    )
    
    def truncated_text(self, obj):
        return Truncator(obj.text).chars(60)
    truncated_text.short_description = 'Текст варианта'

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('enrollment_id', 'student', 'course', 'enrollment_date', 'completion_date', 'status', 'duration_days')
    list_filter = ('status', 'enrollment_date', 'completion_date', 'course')
    search_fields = ('enrollment_id', 'student__user__username', 'student__user__first_name', 'course__title')
    raw_id_fields = ('student', 'course')
    readonly_fields = ('enrollment_id', 'duration_days')
    date_hierarchy = 'enrollment_date'
    ordering = ('-enrollment_date',)
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('enrollment_id', 'student', 'course', 'status')
        }),
        ('Даты', {
            'fields': ('enrollment_date', 'completion_date')
        }),
        ('Статистика', {
            'fields': ('duration_days',),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['mark_completed', 'mark_active', 'mark_cancelled']
    
    def duration_days(self, obj):
        if obj.completion_date and obj.enrollment_date:
            return (obj.completion_date - obj.enrollment_date).days
        return '-'
    duration_days.short_description = 'Дней обучения'
    
    def mark_completed(self, request, queryset):
        from django.utils import timezone
        updated = queryset.update(status='completed', completion_date=timezone.now().date())
        self.message_user(request, f'{updated} записей отмечены как завершенные')
    mark_completed.short_description = "Отметить как завершенные"
    
    def mark_active(self, request, queryset):
        updated = queryset.update(status='active', completion_date=None)
        self.message_user(request, f'{updated} записей отмечены как активные')
    mark_active.short_description = "Отметить как активные"
    
    def mark_cancelled(self, request, queryset):
        updated = queryset.update(status='cancelled')
        self.message_user(request, f'{updated} записей отмечены как отмененные')
    mark_cancelled.short_description = "Отметить как отмененные"

@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('submission_id', 'student', 'test', 'submission_time', 'attempt_number', 'status', 'has_result')
    list_filter = ('status', 'submission_time', 'test', 'test__module__course')
    search_fields = ('submission_id', 'student__user__username', 'test__title', 'answer_data')
    raw_id_fields = ('student', 'test')
    readonly_fields = ('submission_id', 'submission_time', 'has_result')
    date_hierarchy = 'submission_time'
    ordering = ('-submission_time',)
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('submission_id', 'student', 'test', 'status')
        }),
        ('Детали попытки', {
            'fields': ('submission_time', 'attempt_number', 'answer_data')
        }),
        ('Результат', {
            'fields': ('has_result',),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['mark_as_graded', 'mark_as_pending', 'mark_as_review']
    
    def has_result(self, obj):
        return hasattr(obj, 'result') and obj.result is not None
    has_result.short_description = 'Есть результат'
    has_result.boolean = True
    
    def mark_as_graded(self, request, queryset):
        updated = queryset.update(status='graded')
        self.message_user(request, f'{updated} отправок отмечены как проверенные')
    mark_as_graded.short_description = "Отметить как проверенные"
    
    def mark_as_pending(self, request, queryset):
        updated = queryset.update(status='submitted')
        self.message_user(request, f'{updated} отправок отмечены как ожидающие проверки')
    mark_as_pending.short_description = "Вернуть на проверку"
    
    def mark_as_review(self, request, queryset):
        updated = queryset.update(status='in_review')
        self.message_user(request, f'{updated} отправок отмечены как в процессе проверки')
    mark_as_review.short_description = "Отметить как в процессе проверки"

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('result_id', 'submission_info', 'instructor', 'score', 'max_score', 'percentage', 'graded_at')
    list_filter = ('graded_at', 'instructor')
    search_fields = ('result_id', 'submission__student__user__username', 'instructor__user__username', 'feedback')
    raw_id_fields = ('submission', 'instructor')
    readonly_fields = ('result_id', 'graded_at', 'max_score', 'percentage')
    date_hierarchy = 'graded_at'
    ordering = ('-graded_at',)
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('result_id', 'submission', 'instructor')
        }),
        ('Оценка', {
            'fields': ('score', 'max_score', 'percentage', 'feedback')
        }),
        ('Даты', {
            'fields': ('graded_at',),
            'classes': ('collapse',)
        }),
    )
    
    def submission_info(self, obj):
        return f"{obj.submission.student.user.get_full_name()} - {obj.submission.test.title}"
    submission_info.short_description = 'Отправка'
    
    def max_score(self, obj):
        return obj.submission.test.max_score
    max_score.short_description = 'Макс. балл'
    
    def percentage(self, obj):
        if obj.submission.test.max_score > 0:
            percent = (obj.score / obj.submission.test.max_score) * 100
            color = "green" if percent >= obj.submission.test.passing_score else "red"
            return format_html('<span style="color: {};">{:.1f}%</span>', color, percent)
        return "0%"
    percentage.short_description = 'Процент'

@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('report_id', 'title', 'report_type', 'format', 'generated_by', 'generated_at', 'has_file')
    list_filter = ('report_type', 'format', 'generated_at')
    search_fields = ('report_id', 'title', 'generated_by__username')
    raw_id_fields = ('generated_by', 'course', 'student', 'test')
    readonly_fields = ('report_id', 'generated_at', 'has_file')
    date_hierarchy = 'generated_at'
    ordering = ('-generated_at',)
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('report_id', 'title', 'report_type', 'format', 'generated_by')
        }),
        ('Объект отчета', {
            'fields': ('course', 'student', 'test'),
            'description': 'Выберите объект, для которого создается отчет'
        }),
        ('Файл', {
            'fields': ('file_path', 'has_file')
        }),
        ('Дата создания', {
            'fields': ('generated_at',),
            'classes': ('collapse',)
        }),
    )
    
    def has_file(self, obj):
        return bool(obj.file_path)
    has_file.short_description = 'Файл создан'
    has_file.boolean = True

# Модели для системы обучения
@admin.register(LearningTopic)
class LearningTopicAdmin(admin.ModelAdmin):
    list_display = ('topic_id', 'title', 'position', 'estimated_hours', 'lessons_count', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('topic_id', 'title', 'description')
    readonly_fields = ('topic_id', 'lessons_count')
    ordering = ('position', 'title')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('topic_id', 'title', 'description', 'position')
        }),
        ('Параметры', {
            'fields': ('estimated_hours', 'is_active')
        }),
        ('Статистика', {
            'fields': ('lessons_count',),
            'classes': ('collapse',)
        }),
    )
    
    inlines = [LessonInline]
    
    actions = ['activate_topics', 'deactivate_topics']
    
    def lessons_count(self, obj):
        count = Lesson.objects.filter(topic=obj).count()
        url = reverse('admin:core_lesson_changelist') + f'?topic__id__exact={obj.topic_id}'
        return format_html('<a href="{}">{} уроков</a>', url, count)
    lessons_count.short_description = 'Уроки'
    
    def activate_topics(self, request, queryset):
        updated = queryset.update(is_active=True)
        self.message_user(request, f'{updated} тем активировано')
    activate_topics.short_description = "Активировать темы"
    
    def deactivate_topics(self, request, queryset):
        updated = queryset.update(is_active=False)
        self.message_user(request, f'{updated} тем деактивировано')
    deactivate_topics.short_description = "Деактивировать темы"

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('lesson_id', 'title', 'topic', 'lesson_type', 'duration_minutes', 'position', 'is_published', 'progress_count')
    list_filter = ('lesson_type', 'is_published', 'topic')
    search_fields = ('lesson_id', 'title', 'topic__title', 'content')
    raw_id_fields = ('topic',)
    readonly_fields = ('lesson_id', 'progress_count')
    ordering = ('topic', 'position')
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('lesson_id', 'title', 'topic', 'lesson_type', 'position')
        }),
        ('Контент', {
            'fields': ('content', 'resources')
        }),
        ('Медиа', {
            'fields': ('video_url', 'duration_minutes'),
            'classes': ('collapse',)
        }),
        ('Публикация', {
            'fields': ('is_published',)
        }),
        ('Статистика', {
            'fields': ('progress_count',),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['publish_lessons', 'unpublish_lessons']
    
    def progress_count(self, obj):
        count = StudentProgress.objects.filter(lesson=obj).count()
        completed = StudentProgress.objects.filter(lesson=obj, completed=True).count()
        url = reverse('admin:core_studentprogress_changelist') + f'?lesson__id__exact={obj.lesson_id}'
        return format_html('<a href="{}">{} / {} завершено</a>', url, completed, count)
    progress_count.short_description = 'Прогресс студентов'
    
    def publish_lessons(self, request, queryset):
        updated = queryset.update(is_published=True)
        self.message_user(request, f'{updated} уроков опубликовано')
    publish_lessons.short_description = "Опубликовать уроки"
    
    def unpublish_lessons(self, request, queryset):
        updated = queryset.update(is_published=False)
        self.message_user(request, f'{updated} уроков снято с публикации')
    unpublish_lessons.short_description = "Снять с публикации"

@admin.register(LearningPath)
class LearningPathAdmin(admin.ModelAdmin):
    list_display = ('path_id', 'course', 'topic', 'position')
    list_filter = ('course',)
    search_fields = ('path_id', 'course__title', 'topic__title')
    raw_id_fields = ('course', 'topic')
    readonly_fields = ('path_id',)
    ordering = ('course', 'position')
    
    fieldsets = (
        (None, {
            'fields': ('path_id', 'course', 'topic', 'position')
        }),
    )

@admin.register(StudentProgress)
class StudentProgressAdmin(admin.ModelAdmin):
    list_display = ('progress_id', 'student', 'lesson', 'completed', 'completed_at', 'time_spent_minutes', 'score')
    list_filter = ('completed', 'completed_at', 'lesson__topic')
    search_fields = ('progress_id', 'student__user__username', 'lesson__title', 'notes')
    raw_id_fields = ('student', 'lesson')
    readonly_fields = ('progress_id',)
    date_hierarchy = 'completed_at'
    ordering = ('-completed_at',)
    
    fieldsets = (
        ('Основная информация', {
            'fields': ('progress_id', 'student', 'lesson')
        }),
        ('Прогресс', {
            'fields': ('completed', 'completed_at', 'time_spent_minutes')
        }),
        ('Результаты', {
            'fields': ('score', 'notes')
        }),
    )
    
    actions = ['mark_completed', 'mark_incomplete']
    
    def mark_completed(self, request, queryset):
        from django.utils import timezone
        updated = queryset.update(completed=True, completed_at=timezone.now())
        self.message_user(request, f'{updated} записей отмечены как завершенные')
    mark_completed.short_description = "Отметить как завершенные"
    
    def mark_incomplete(self, request, queryset):
        updated = queryset.update(completed=False, completed_at=None)
        self.message_user(request, f'{updated} записей отмечены как незавершенные')
    mark_incomplete.short_description = "Отметить как незавершенные"

# Группировка в админке
from django.contrib.admin import ModelAdmin

class UserManagementAdmin(ModelAdmin):
    pass

class CourseManagementAdmin(ModelAdmin):
    pass

class TestManagementAdmin(ModelAdmin):
    pass

class LearningSystemAdmin(ModelAdmin):
    pass


admin.site._registry[CustomUser].__class__ = UserManagementAdmin
admin.site._registry[Student].__class__ = UserManagementAdmin  
admin.site._registry[Instructor].__class__ = UserManagementAdmin

admin.site._registry[Course].__class__ = CourseManagementAdmin
admin.site._registry[Module].__class__ = CourseManagementAdmin
admin.site._registry[Enrollment].__class__ = CourseManagementAdmin

admin.site._registry[Test].__class__ = TestManagementAdmin
admin.site._registry[Question].__class__ = TestManagementAdmin
admin.site._registry[Choice].__class__ = TestManagementAdmin
admin.site._registry[Submission].__class__ = TestManagementAdmin
admin.site._registry[Result].__class__ = TestManagementAdmin

admin.site._registry[LearningTopic].__class__ = LearningSystemAdmin
admin.site._registry[Lesson].__class__ = LearningSystemAdmin
admin.site._registry[LearningPath].__class__ = LearningSystemAdmin
admin.site._registry[StudentProgress].__class__ = LearningSystemAdmin
