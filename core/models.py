from django.conf import settings
from django.contrib.auth.models import AbstractUser
import uuid
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('student', 'Студент'),
        ('instructor', 'Преподаватель'),
        ('admin', 'Администратор'),
    )
    
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='student')
    phone = models.CharField(max_length=20, blank=True)
    department = models.CharField(max_length=100, blank=True)
    
    class Meta:
        db_table = 'custom_user'
    
    def is_student(self):
        result = self.role == 'student'
        return result
    
    def is_instructor(self):
        result = self.role == 'instructor'
        return result
    
    def is_admin(self):
        result = self.role == 'admin' or self.is_superuser
        return result
    
    def get_role_display(self):
        return dict(self.ROLE_CHOICES).get(self.role, self.role)

class Student(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, primary_key=True)
    student_id = models.CharField(max_length=20, unique=True)
    enrollment_year = models.IntegerField()
    group = models.CharField(max_length=20, blank=True)
    
    class Meta:
        db_table = 'student'

class Instructor(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE, primary_key=True)
    instructor_id = models.CharField(max_length=20, unique=True)
    academic_degree = models.CharField(max_length=100, blank=True)
    position = models.CharField(max_length=100, blank=True)
    
    class Meta:
        db_table = 'instructor'


class Course(models.Model):
    course_id     = models.CharField(primary_key=True, max_length=36)
    title         = models.CharField(max_length=100)
    description   = models.TextField(blank=True)
    start_date    = models.DateField()
    end_date      = models.DateField(null=True, blank=True)
    credits       = models.IntegerField()
    instructor    = models.ForeignKey(Instructor, on_delete=models.DO_NOTHING, db_column='instructor_id')
    status        = models.CharField(max_length=20)

    class Meta:
        db_table = 'course'

    def __str__(self):
        return self.title


class Module(models.Model):
    module_id          = models.CharField(primary_key=True, max_length=36)
    title              = models.CharField(max_length=100)
    description        = models.TextField(blank=True)
    position           = models.IntegerField()
    course             = models.ForeignKey(Course, on_delete=models.DO_NOTHING, db_column='course_id')
    release_date       = models.DateField(null=True, blank=True)
    estimated_duration = models.IntegerField(null=True, blank=True)
    is_mandatory       = models.BooleanField(default=True)

    class Meta:
        db_table = 'module'

    def __str__(self):
        return f"{self.title} ({self.course})"


class Test(models.Model):
    test_id          = models.CharField(primary_key=True, max_length=36)
    title            = models.CharField(max_length=100)
    test_type        = models.CharField(max_length=20)
    max_score        = models.IntegerField()
    module           = models.ForeignKey(Module, on_delete=models.DO_NOTHING, db_column='module_id')
    duration         = models.IntegerField(null=True, blank=True)
    attempts_allowed = models.IntegerField(default=1)
    passing_score    = models.IntegerField()

    class Meta:
        db_table = 'test'

    def __str__(self):
        return self.title


class Question(models.Model):
    QUESTION_TYPES = (
        ('multiple_choice', 'Множественный выбор'),
        ('text', 'Развернутый ответ'),
        ('short_answer', 'Краткий ответ'),
        ('true_false', 'Верно/Неверно'),
    )
    
    question_id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4)
    text = models.TextField()
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES, default='multiple_choice')
    weight = models.IntegerField(default=1)
    test = models.ForeignKey(Test, on_delete=models.DO_NOTHING, db_column='test_id')
    
    # Добавьте это поле для связи с вариантами ответов
    correct_answer = models.TextField(blank=True, null=True)  # Для хранения правильного ответа

    class Meta:
        db_table = 'question'

    def __str__(self):
        return f"Question {self.question_id} on {self.test}"

    def get_sample_choices(self):
        """Временный метод для демонстрации вариантов ответов"""
        if self.question_type == 'multiple_choice':
            return [
                "Первый вариант ответа",
                "Второй вариант ответа", 
                "Третий вариант ответа",
                "Четвертый вариант ответа"
            ]
        elif self.question_type == 'true_false':
            return ["Верно", "Неверно"]
        return []

class Choice(models.Model):
    choice_id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4)
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='choices')
    text = models.TextField()
    is_correct = models.BooleanField(default=False)
    position = models.IntegerField(default=0)
    
    class Meta:
        db_table = 'choice'
        ordering = ['position']

    def __str__(self):
        return f"Choice {self.choice_id} for {self.question}"

class Enrollment(models.Model):
    enrollment_id     = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4)
    student           = models.ForeignKey(Student, on_delete=models.DO_NOTHING, db_column='student_id')
    course            = models.ForeignKey(Course, on_delete=models.DO_NOTHING, db_column='course_id')
    enrollment_date   = models.DateField()
    completion_status = models.CharField(max_length=20)

    class Meta:
        db_table = 'enrollment'

    def __str__(self):
        return f"{self.student} ↔ {self.course}"


class Submission(models.Model):
    submission_id   = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4)
    submission_time = models.DateTimeField(auto_now_add=True)
    answer_data     = models.TextField()
    student         = models.ForeignKey(Student, on_delete=models.DO_NOTHING, db_column='student_id')
    test            = models.ForeignKey(Test, on_delete=models.DO_NOTHING, db_column='test_id')
    attempt_number  = models.IntegerField(default=1)
    status          = models.CharField(max_length=20)

    class Meta:
        db_table = 'submission'

    def __str__(self):
        return f"Submission {self.submission_id}"


class Result(models.Model):
    result_id     = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4)
    score         = models.IntegerField()
    feedback      = models.TextField(blank=True)
    submission    = models.OneToOneField(Submission, on_delete=models.DO_NOTHING, db_column='submission_id')
    instructor    = models.ForeignKey(Instructor, on_delete=models.DO_NOTHING, db_column='instructor_id')
    graded_at     = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'result'

    def __str__(self):
        return f"Result {self.result_id} — {self.score}"


def report_file_path(instance, filename):
    # Сохраняем в reports/год/месяц/
    return f'reports/{instance.generated_at.year}/{instance.generated_at.month}/{uuid.uuid4()}_{filename}'

class Report(models.Model):
    REPORT_FORMATS = [
        ('pdf', 'PDF'),
        ('xlsx', 'Excel'),
        ('docx', 'Word'),
        ('csv', 'CSV'),
    ]

    REPORT_TYPES = [
        ('course', 'Отчет по курсу'),
        ('student', 'Отчет по студенту'),
        ('test', 'Отчет по тесту'),
        ('system', 'Системный отчет'),
    ]

    report_id = models.CharField(primary_key=True, max_length=36)
    title = models.CharField(max_length=255)
    report_type = models.CharField(max_length=20, choices=REPORT_TYPES, default='course')
    format = models.CharField(max_length=10, choices=REPORT_FORMATS)
    course = models.ForeignKey('Course', on_delete=models.CASCADE, null=True, blank=True)
    student = models.ForeignKey('Student', on_delete=models.CASCADE, null=True, blank=True)
    test = models.ForeignKey('Test', on_delete=models.CASCADE, null=True, blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)
    generated_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    file_path = models.CharField(max_length=255, null=True, blank=True)

    class Meta:
        db_table = 'report'

    def __str__(self):
        return f"{self.title} ({self.get_format_display()})"

    def get_format_display(self):
        format_names = {'pdf': 'PDF', 'xlsx': 'Excel', 'docx': 'Word', 'csv': 'CSV'}
        return format_names.get(self.format, self.format.upper())

class LearningTopic(models.Model):
    """Тема обучения по дискретной математике"""
    topic_id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4)
    title = models.CharField(max_length=200)
    description = models.TextField()
    position = models.IntegerField(default=0)
    estimated_hours = models.IntegerField(default=2)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'learning_topic'
        ordering = ['position']
    
    def __str__(self):
        return self.title

class Lesson(models.Model):
    """Урок в рамках темы"""
    LESSON_TYPES = [
        ('text', 'Текстовый урок'),
        ('video', 'Видеоурок'),
        ('interactive', 'Интерактивный урок'),
        ('practice', 'Практическое занятие'),
    ]
    
    lesson_id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4)
    topic = models.ForeignKey(LearningTopic, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    content = models.TextField(help_text="Основной контент урока в формате HTML/Markdown")
    lesson_type = models.CharField(max_length=20, choices=LESSON_TYPES, default='text')
    duration_minutes = models.IntegerField(default=30)
    position = models.IntegerField(default=0)
    video_url = models.URLField(blank=True, null=True)
    resources = models.TextField(blank=True, help_text="Дополнительные ресурсы")
    is_published = models.BooleanField(default=True)
    
    class Meta:
        db_table = 'lesson'
        ordering = ['topic', 'position']
    
    def __str__(self):
        return f"{self.topic.title} - {self.title}"
    
class StudentProgress(models.Model):
    """Прогресс студента в обучении"""
    progress_id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    time_spent_minutes = models.IntegerField(default=0)
    score = models.IntegerField(null=True, blank=True)
    notes = models.TextField(blank=True)
    
    class Meta:
        db_table = 'student_progress'
        unique_together = ['student', 'lesson']
    
    def __str__(self):
        return f"{self.student} - {self.lesson}"
    
class LearningPath(models.Model):
    """Путь обучения - связь курсов и тем"""
    path_id = models.CharField(primary_key=True, max_length=36, default=uuid.uuid4)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    topic = models.ForeignKey(LearningTopic, on_delete=models.CASCADE)
    position = models.IntegerField(default=0)
    
    class Meta:
        db_table = 'learning_path'
        ordering = ['position']
        unique_together = ['course', 'topic']
