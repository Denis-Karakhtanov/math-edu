import pandas as pd
import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from docx import Document
from django.db.models import Count, Avg, Max, Min, Q
from django.db import models
import datetime
import uuid
import os
from django.conf import settings
from .models import Course, Student, Test, Enrollment, Module, Submission, Result, Question, Instructor, CustomUser

class ReportGenerator:
    
    @staticmethod
    def generate_course_report(course_id, format_type, user):
        """Генерация отчета по курсу с использованием Django ORM"""
        print(f"Generating course report for course_id: {course_id}")
        try:
            # Получаем курс
            try:
                course = Course.objects.select_related('instructor__user').get(course_id=course_id)
            except Course.DoesNotExist:
                return None, "Курс не найден"
            
            print(f"Course found: {course.title}")
            
            # Формируем данные о курсе
            course_data = (
                course.title,
                course.description,
                course.start_date,
                course.end_date,
                course.credits,
                course.instructor.user.first_name if course.instructor and course.instructor.user else "Неизвестно",
                course.instructor.user.last_name if course.instructor and course.instructor.user else "Преподаватель"
            )
            print(f"Course data: {course_data}")
            
            # Статистика через ORM
            total_students = Enrollment.objects.filter(course=course).values('student').distinct().count()
            total_modules = Module.objects.filter(course=course).count()
            total_tests = Test.objects.filter(module__course=course).count()
            
            # Статистика баллов
            stats_agg = Result.objects.filter(
                submission__test__module__course=course
            ).aggregate(
                avg_score=Avg('score'),
                max_score=Max('score'),
                min_score=Min('score')
            )
            
            stats = (
                total_students,
                total_modules,
                total_tests,
                stats_agg['avg_score'],
                stats_agg['max_score'],
                stats_agg['min_score']
            )
            print(f"Course stats: {stats}")
            
            # Список студентов и их прогресс
            students_data = []
            enrollments = Enrollment.objects.filter(course=course).select_related('student__user')
            
            for enrollment in enrollments:
                student = enrollment.student
                
                # Количество завершенных тестов
                completed_tests = Submission.objects.filter(
                    student=student,
                    test__module__course=course
                ).count()
                
                # Средний балл
                avg_score_result = Result.objects.filter(
                    submission__student=student,
                    submission__test__module__course=course
                ).aggregate(avg=Avg('score'))
                avg_score = avg_score_result['avg']
                
                students_data.append((
                    student.student_id,
                    student.user.first_name,
                    student.user.last_name,
                    student.user.email,
                    enrollment.enrollment_date,
                    completed_tests,
                    avg_score
                ))
            
            print(f"Students data: {len(students_data)} students found")
            
            course_title = course_data[0]
            report_title = f"Отчет по курсу: {course_title}"
            
            # Генерация отчета
            if format_type == 'pdf':
                return ReportGenerator._generate_course_pdf(report_title, course_data, stats, students_data, user)
            elif format_type == 'xlsx':
                return ReportGenerator._generate_course_excel(report_title, course_data, stats, students_data, user)
            elif format_type == 'docx':
                return ReportGenerator._generate_course_word(report_title, course_data, stats, students_data, user)
            elif format_type == 'csv':
                return ReportGenerator._generate_course_csv(report_title, course_data, stats, students_data, user)
            else:
                return None, "Неподдерживаемый формат"
                
        except Exception as e:
            print(f"Error in generate_course_report: {str(e)}")
            import traceback
            print(f"Traceback: {traceback.format_exc()}")
            return None, f"Ошибка при генерации отчета: {str(e)}"
        
    @staticmethod
    def _generate_test_pdf(title, test_data, stats, questions, student_results, user):
        """Генерация PDF отчета по тесту"""
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Заголовок
        title_style = styles['Heading1']
        title_style.alignment = 1
        story.append(Paragraph(title, title_style))
        story.append(Spacer(1, 12))
        
        # Информация о тесте
        story.append(Paragraph("Информация о тесте", styles['Heading2']))
        test_info = [
            ["Название:", test_data[0]],
            ["Тип:", test_data[1]],
            ["Макс. балл:", str(test_data[2])],
            ["Длительность:", f"{test_data[3]} мин" if test_data[3] else "—"],
            ["Попыток разрешено:", str(test_data[4])],
            ["Проходной балл:", str(test_data[5])],
            ["Модуль:", test_data[6]],
            ["Курс:", test_data[7]],
            ["Преподаватель:", f"{test_data[8]} {test_data[9]}"],
        ]
        
        test_table = Table(test_info, colWidths=[150, 300])
        test_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        story.append(test_table)
        story.append(Spacer(1, 12))
        
        # Статистика теста
        story.append(Paragraph("Статистика теста", styles['Heading2']))
        stats_data = [
            ["Всего студентов:", str(stats[0] or 0)],
            ["Всего попыток:", str(stats[1] or 0)],
            ["Средний балл:", f"{stats[2]:.2f}" if stats[2] else "—"],
            ["Максимальный балл:", str(stats[3] or "—")],
            ["Минимальный балл:", str(stats[4] or "—")],
            ["Сдали тест:", str(stats[5] or 0)],
            ["Не сдали тест:", str(stats[6] or 0)],
        ]
        
        stats_table = Table(stats_data, colWidths=[150, 100])
        stats_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
        ]))
        story.append(stats_table)
        story.append(Spacer(1, 12))
        
        # Вопросы теста
        if questions:
            story.append(Paragraph("Вопросы теста", styles['Heading2']))
            for i, question in enumerate(questions, 1):
                story.append(Paragraph(f"Вопрос {i}: {question[1]}", styles['Normal']))
                story.append(Paragraph(f"Тип: {question[2]}, Вес: {question[3]}", styles['Italic']))
                story.append(Spacer(1, 6))
        
        # Результаты студентов
        if student_results:
            story.append(Paragraph("Результаты студентов", styles['Heading2']))
            result_headers = ["Студент", "ID", "Балл", "Попытка", "Дата отправки", "Дата оценки"]
            result_data = [result_headers]
            
            for result in student_results:
                result_data.append([
                    f"{result[0]} {result[1]}",
                    result[2],
                    str(result[3]) if result[3] is not None else "—",
                    str(result[6]),
                    result[7].strftime("%d.%m.%Y %H:%M") if result[7] else "—",
                    result[5].strftime("%d.%m.%Y %H:%M") if result[5] else "—"
                ])
            
            result_table = Table(result_data, repeatRows=1)
            result_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 7),
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(result_table)
        
        # Подпись
        story.append(Spacer(1, 20))
        story.append(Paragraph(f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}", styles['Normal']))
        story.append(Paragraph(f"Пользователь: {user.get_full_name()}", styles['Normal']))
        
        doc.build(story)
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_test_excel(title, test_data, stats, questions, student_results, user):
        """Генерация Excel отчета по тесту"""
        buffer = io.BytesIO()
        
        with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
            # Лист с информацией о тесте
            test_info = pd.DataFrame({
                'Параметр': ['Название', 'Тип', 'Макс. балл', 'Длительность', 'Попыток разрешено', 'Проходной балл', 'Модуль', 'Курс', 'Преподаватель'],
                'Значение': [
                    test_data[0],
                    test_data[1],
                    test_data[2],
                    f"{test_data[3]} мин" if test_data[3] else "—",
                    test_data[4],
                    test_data[5],
                    test_data[6],
                    test_data[7],
                    f"{test_data[8]} {test_data[9]}"
                ]
            })
            test_info.to_excel(writer, sheet_name='Информация о тесте', index=False)
            
            # Лист со статистикой
            stats_info = pd.DataFrame({
                'Параметр': ['Всего студентов', 'Всего попыток', 'Средний балл', 'Максимальный балл', 'Минимальный балл', 'Сдали тест', 'Не сдали тест'],
                'Значение': [
                    stats[0] or 0,
                    stats[1] or 0,
                    f"{stats[2]:.2f}" if stats[2] else "—",
                    stats[3] or "—",
                    stats[4] or "—",
                    stats[5] or 0,
                    stats[6] or 0
                ]
            })
            stats_info.to_excel(writer, sheet_name='Статистика', index=False)
            
            # Лист с вопросами
            if questions:
                questions_data = []
                for i, question in enumerate(questions, 1):
                    questions_data.append({
                        '№': i,
                        'Текст вопроса': question[1],
                        'Тип вопроса': question[2],
                        'Вес': question[3]
                    })
                
                questions_df = pd.DataFrame(questions_data)
                questions_df.to_excel(writer, sheet_name='Вопросы', index=False)
            
            # Лист с результатами
            if student_results:
                results_data = []
                for result in student_results:
                    results_data.append({
                        'Фамилия': result[1],
                        'Имя': result[0],
                        'ID студента': result[2],
                        'Балл': result[3] if result[3] is not None else "—",
                        'Попытка': result[6],
                        'Дата отправки': result[7].strftime("%d.%m.%Y %H:%M") if result[7] else "—",
                        'Дата оценки': result[5].strftime("%d.%m.%Y %H:%M") if result[5] else "—",
                        'Комментарий': result[4] or "—"
                    })
                
                results_df = pd.DataFrame(results_data)
                results_df.to_excel(writer, sheet_name='Результаты', index=False)
        
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_test_word(title, test_data, stats, questions, student_results, user):
        """Генерация Word отчета по тесту"""
        buffer = io.BytesIO()
        document = Document()
        
        # Заголовок
        document.add_heading(title, 0)
        document.add_paragraph(f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}")
        document.add_paragraph(f"Пользователь: {user.get_full_name()}")
        document.add_paragraph()
        
        # Информация о тесте
        document.add_heading('Информация о тесте', level=1)
        document.add_paragraph(f"Название: {test_data[0]}")
        document.add_paragraph(f"Тип: {test_data[1]}")
        document.add_paragraph(f"Макс. балл: {test_data[2]}")
        document.add_paragraph(f"Длительность: {test_data[3]} мин" if test_data[3] else "Длительность: —")
        document.add_paragraph(f"Попыток разрешено: {test_data[4]}")
        document.add_paragraph(f"Проходной балл: {test_data[5]}")
        document.add_paragraph(f"Модуль: {test_data[6]}")
        document.add_paragraph(f"Курс: {test_data[7]}")
        document.add_paragraph(f"Преподаватель: {test_data[8]} {test_data[9]}")
        document.add_paragraph()
        
        # Статистика теста
        document.add_heading('Статистика теста', level=1)
        document.add_paragraph(f"Всего студентов: {stats[0] or 0}")
        document.add_paragraph(f"Всего попыток: {stats[1] or 0}")
        document.add_paragraph(f"Средний балл: {stats[2]:.2f}" if stats[2] else "Средний балл: —")
        document.add_paragraph(f"Максимальный балл: {stats[3] or '—'}")
        document.add_paragraph(f"Минимальный балл: {stats[4] or '—'}")
        document.add_paragraph(f"Сдали тест: {stats[5] or 0}")
        document.add_paragraph(f"Не сдали тест: {stats[6] or 0}")
        document.add_paragraph()
        
        # Вопросы теста
        if questions:
            document.add_heading('Вопросы теста', level=1)
            for i, question in enumerate(questions, 1):
                document.add_paragraph(f"Вопрос {i}: {question[1]}", style='List Number')
                document.add_paragraph(f"Тип: {question[2]}, Вес: {question[3]}", style='Intense Quote')
            document.add_paragraph()
        
        # Результаты студентов
        if student_results:
            document.add_heading('Результаты студентов', level=1)
            table = document.add_table(rows=1, cols=6)
            table.style = 'Table Grid'
            
            # Заголовки таблицы
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = 'Студент'
            hdr_cells[1].text = 'ID'
            hdr_cells[2].text = 'Балл'
            hdr_cells[3].text = 'Попытка'
            hdr_cells[4].text = 'Дата отправки'
            hdr_cells[5].text = 'Дата оценки'
            
            # Данные результатов
            for result in student_results:
                row_cells = table.add_row().cells
                row_cells[0].text = f"{result[0]} {result[1]}"
                row_cells[1].text = result[2]
                row_cells[2].text = str(result[3]) if result[3] is not None else "—"
                row_cells[3].text = str(result[6])
                row_cells[4].text = result[7].strftime("%d.%m.%Y %H:%M") if result[7] else "—"
                row_cells[5].text = result[5].strftime("%d.%m.%Y %H:%M") if result[5] else "—"
        
        document.save(buffer)
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_test_csv(title, test_data, stats, questions, student_results, user):
        """Генерация CSV отчета по тесту"""
        buffer = io.BytesIO()
        
        content = f"{title}\n"
        content += f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}\n"
        content += f"Пользователь: {user.get_full_name()}\n\n"
        
        # Информация о тесте
        content += "Информация о тесте:\n"
        content += f"Название:,{test_data[0]}\n"
        content += f"Тип:,{test_data[1]}\n"
        content += f"Макс. балл:,{test_data[2]}\n"
        content += f"Длительность:,{test_data[3]} мин\n" if test_data[3] else "Длительность:,—\n"
        content += f"Попыток разрешено:,{test_data[4]}\n"
        content += f"Проходной балл:,{test_data[5]}\n"
        content += f"Модуль:,{test_data[6]}\n"
        content += f"Курс:,{test_data[7]}\n"
        content += f"Преподаватель:,{test_data[8]} {test_data[9]}\n\n"
        
        # Статистика теста
        content += "Статистика теста:\n"
        content += f"Всего студентов:,{stats[0] or 0}\n"
        content += f"Всего попыток:,{stats[1] or 0}\n"
        content += f"Средний балл:,{stats[2]:.2f}\n" if stats[2] else "Средний балл:,—\n"
        content += f"Максимальный балл:,{stats[3] or '—'}\n"
        content += f"Минимальный балл:,{stats[4] or '—'}\n"
        content += f"Сдали тест:,{stats[5] or 0}\n"
        content += f"Не сдали тест:,{stats[6] or 0}\n\n"
        
        # Вопросы теста
        if questions:
            content += "Вопросы теста:\n"
            content += "№,Текст вопроса,Тип вопроса,Вес\n"
            for i, question in enumerate(questions, 1):
                content += f"{i},\"{question[1]}\",{question[2]},{question[3]}\n"
            content += "\n"
        
        # Результаты студентов
        if student_results:
            content += "Результаты студентов:\n"
            content += "Фамилия,Имя,ID студента,Балл,Попытка,Дата отправки,Дата оценки,Комментарий\n"
            for result in student_results:
                content += f"{result[1]},{result[0]},{result[2]},{result[3] if result[3] is not None else '—'},{result[6]},{result[7].strftime('%d.%m.%Y %H:%M') if result[7] else '—'},{result[5].strftime('%d.%m.%Y %H:%M') if result[5] else '—'},\"{result[4] or '—'}\"\n"
        
        buffer.write(content.encode('utf-8'))
        buffer.seek(0)
        return buffer, None
    
    @staticmethod
    def generate_test_report(test_id, format_type, user):
        """Генерация отчета по тесту с использованием Django ORM"""
        print(f"Generating test report for test_id: {test_id}")
        try:
            # Получаем тест
            try:
                test = Test.objects.select_related(
                    'module__course__instructor__user'
                ).get(test_id=test_id)
            except Test.DoesNotExist:
                return None, "Тест не найден"
            
            print(f"Test found: {test.title}")
            
            # Данные теста
            test_data = (
                test.title,
                test.test_type,
                test.max_score,
                test.duration,
                test.attempts_allowed,
                test.passing_score,
                test.module.title,
                test.module.course.title,
                test.module.course.instructor.user.first_name if test.module.course.instructor and test.module.course.instructor.user else "Неизвестно",
                test.module.course.instructor.user.last_name if test.module.course.instructor and test.module.course.instructor.user else "Преподаватель"
            )
            print(f"Test data: {test_data}")
            
            # Статистика теста
            # Уникальные студенты
            unique_students = Submission.objects.filter(test=test).values('student').distinct().count()
            
            # Всего попыток
            total_submissions = Submission.objects.filter(test=test).count()
            
            # Статистика баллов
            stats_agg = Result.objects.filter(
                submission__test=test
            ).aggregate(
                avg_score=Avg('score'),
                max_score=Max('score'),
                min_score=Min('score')
            )
            
            # Количество сдавших/не сдавших
            passed_count = Result.objects.filter(
                submission__test=test,
                score__gte=test.passing_score
            ).count()
            
            failed_count = Result.objects.filter(
                submission__test=test,
                score__lt=test.passing_score
            ).count()
            
            stats = (
                unique_students,
                total_submissions,
                stats_agg['avg_score'],
                stats_agg['max_score'],
                stats_agg['min_score'],
                passed_count,
                failed_count
            )
            print(f"Test stats: {stats}")
            
            # Вопросы теста
            questions_data = []
            questions = Question.objects.filter(test=test)
            
            for question in questions:
                questions_data.append((
                    str(question.question_id),
                    question.text,
                    question.question_type,
                    question.weight
                ))
            print(f"Questions data: {len(questions_data)} questions found")
            
            # Результаты студентов
            student_results_data = []
            submissions = Submission.objects.filter(test=test).select_related(
                'student__user', 'result'
            )
            
            for submission in submissions:
                student = submission.student
                result = getattr(submission, 'result', None)
                
                student_results_data.append((
                    student.user.first_name,
                    student.user.last_name,
                    student.student_id,
                    result.score if result else None,
                    result.feedback if result else "",
                    result.graded_at if result else None,
                    submission.attempt_number,
                    submission.submission_time
                ))
            print(f"Student results data: {len(student_results_data)} results found")
            
            report_title = f"Отчет по тесту: {test_data[0]}"
            
            if format_type == 'pdf':
                return ReportGenerator._generate_test_pdf(report_title, test_data, stats, questions_data, student_results_data, user)
            elif format_type == 'xlsx':
                return ReportGenerator._generate_test_excel(report_title, test_data, stats, questions_data, student_results_data, user)
            elif format_type == 'docx':
                return ReportGenerator._generate_test_word(report_title, test_data, stats, questions_data, student_results_data, user)
            elif format_type == 'csv':
                return ReportGenerator._generate_test_csv(report_title, test_data, stats, questions_data, student_results_data, user)
            else:
                return None, "Неподдерживаемый формат"
                
        except Exception as e:
            print(f"Error in generate_test_report: {str(e)}")
            import traceback
            print(f"Traceback: {traceback.format_exc()}")
            return None, f"Ошибка при генерации отчета: {str(e)}"
    
    @staticmethod
    def generate_student_report(student_id, format_type, user):
        """Генерация отчета по студенту с использованием Django ORM"""
        print(f"Generating student report for student_id: {student_id}")
        try:
            # Получаем студента
            try:
                student = Student.objects.select_related('user').get(student_id=student_id)
            except Student.DoesNotExist:
                return None, "Студент не найден"
            
            print(f"Student found: {student.user.get_full_name()}")
            
            # Данные студента
            student_data = (
                student.user.first_name,
                student.user.last_name,
                student.user.email,
                student.student_id,
                student.enrollment_year,
                student.group or ""
            )
            print(f"Student data: {student_data}")
            
            # Курсы студента
            courses_data = []
            enrollments = Enrollment.objects.filter(student=student).select_related('course')
            
            for enrollment in enrollments:
                courses_data.append((
                    enrollment.course.course_id,
                    enrollment.course.title,
                    enrollment.course.start_date,
                    enrollment.course.end_date,
                    enrollment.enrollment_date,
                    enrollment.completion_status
                ))
            print(f"Courses data: {len(courses_data)} courses found")
            
            # Результаты тестов
            results_data = []
            results = Result.objects.filter(
                submission__student=student
            ).select_related(
                'submission__test__module__course',
                'instructor__user'
            )
            
            for result in results:
                test = result.submission.test
                module = test.module
                course = module.course
                instructor = result.instructor
                
                results_data.append((
                    test.title,
                    module.title,
                    course.title,
                    result.score,
                    test.max_score,
                    result.feedback or "",
                    result.graded_at,
                    instructor.user.first_name if instructor and instructor.user else "Неизвестно",
                    instructor.user.last_name if instructor and instructor.user else "Преподаватель"
                ))
            print(f"Results data: {len(results_data)} results found")
            
            report_title = f"Отчет по студенту: {student_data[0]} {student_data[1]}"
            
            if format_type == 'pdf':
                return ReportGenerator._generate_student_pdf(report_title, student_data, courses_data, results_data, user)
            elif format_type == 'xlsx':
                return ReportGenerator._generate_student_excel(report_title, student_data, courses_data, results_data, user)
            elif format_type == 'docx':
                return ReportGenerator._generate_student_word(report_title, student_data, courses_data, results_data, user)
            elif format_type == 'csv':
                return ReportGenerator._generate_student_csv(report_title, student_data, courses_data, results_data, user)
            else:
                return None, "Неподдерживаемый формат"
                
        except Exception as e:
            print(f"Error in generate_student_report: {str(e)}")
            import traceback
            print(f"Traceback: {traceback.format_exc()}")
            return None, f"Ошибка при генерации отчета: {str(e)}"
    
    @staticmethod
    def _generate_student_pdf(title, student_data, courses, results, user):
        """Генерация PDF отчета по студенту"""
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Заголовок
        title_style = styles['Heading1']
        title_style.alignment = 1
        story.append(Paragraph(title, title_style))
        story.append(Spacer(1, 12))
        
        # Информация о студенте
        story.append(Paragraph("Информация о студенте", styles['Heading2']))
        student_info = [
            ["ФИО:", f"{student_data[0]} {student_data[1]}"],
            ["Email:", student_data[2]],
            ["ID студента:", student_data[3]],
            ["Год поступления:", str(student_data[4])],
            ["Группа:", student_data[5] or "—"],
        ]
        
        student_table = Table(student_info, colWidths=[150, 300])
        student_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        story.append(student_table)
        story.append(Spacer(1, 12))
        
        # Курсы студента
        if courses:
            story.append(Paragraph("Курсы студента", styles['Heading2']))
            course_headers = ["Название курса", "Дата начала", "Дата окончания", "Статус"]
            course_data = [course_headers]
            
            for course in courses:
                course_data.append([
                    course[1],
                    course[2].strftime("%d.%m.%Y") if course[2] else "—",
                    course[3].strftime("%d.%m.%Y") if course[3] else "—",
                    course[5] or "—"
                ])
            
            course_table = Table(course_data, repeatRows=1)
            course_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 8),
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(course_table)
            story.append(Spacer(1, 12))
        
        # Результаты тестов
        if results:
            story.append(Paragraph("Результаты тестов", styles['Heading2']))
            result_headers = ["Тест", "Курс", "Балл", "Макс. балл", "Дата оценки", "Преподаватель"]
            result_data = [result_headers]
            
            for result in results:
                result_data.append([
                    result[0],
                    result[2],
                    str(result[3]),
                    str(result[4]),
                    result[6].strftime("%d.%m.%Y %H:%M"),
                    f"{result[7]} {result[8]}"
                ])
            
            result_table = Table(result_data, repeatRows=1)
            result_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 7),
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(result_table)
        
        # Подпись
        story.append(Spacer(1, 20))
        story.append(Paragraph(f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}", styles['Normal']))
        story.append(Paragraph(f"Пользователь: {user.get_full_name()}", styles['Normal']))
        
        doc.build(story)
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_student_excel(title, student_data, courses, results, user):
        """Генерация Excel отчета по студенту"""
        buffer = io.BytesIO()
        
        with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
            # Лист с информацией о студенте
            student_info = pd.DataFrame({
                'Параметр': ['ФИО', 'Email', 'ID студента', 'Год поступления', 'Группа'],
                'Значение': [
                    f"{student_data[0]} {student_data[1]}",
                    student_data[2],
                    student_data[3],
                    student_data[4],
                    student_data[5] or "—"
                ]
            })
            student_info.to_excel(writer, sheet_name='Информация о студенте', index=False)
            
            # Лист с курсами
            if courses:
                courses_data = []
                for course in courses:
                    courses_data.append({
                        'Название курса': course[1],
                        'Дата начала': course[2].strftime("%d.%m.%Y") if course[2] else "—",
                        'Дата окончания': course[3].strftime("%d.%m.%Y") if course[3] else "—",
                        'Дата зачисления': course[4].strftime("%d.%m.%Y"),
                        'Статус': course[5] or "—"
                    })
                
                courses_df = pd.DataFrame(courses_data)
                courses_df.to_excel(writer, sheet_name='Курсы', index=False)
            
            # Лист с результатами
            if results:
                results_data = []
                for result in results:
                    results_data.append({
                        'Тест': result[0],
                        'Модуль': result[1],
                        'Курс': result[2],
                        'Балл': result[3],
                        'Макс. балл': result[4],
                        'Комментарий': result[5] or "—",
                        'Дата оценки': result[6].strftime("%d.%m.%Y %H:%M"),
                        'Преподаватель': f"{result[7]} {result[8]}"
                    })
                
                results_df = pd.DataFrame(results_data)
                results_df.to_excel(writer, sheet_name='Результаты', index=False)
        
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_student_word(title, student_data, courses, results, user):
        """Генерация Word отчета по студенту"""
        buffer = io.BytesIO()
        document = Document()
        
        # Заголовок
        document.add_heading(title, 0)
        document.add_paragraph(f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}")
        document.add_paragraph(f"Пользователь: {user.get_full_name()}")
        document.add_paragraph()
        
        # Информация о студенте
        document.add_heading('Информация о студенте', level=1)
        document.add_paragraph(f"ФИО: {student_data[0]} {student_data[1]}")
        document.add_paragraph(f"Email: {student_data[2]}")
        document.add_paragraph(f"ID студента: {student_data[3]}")
        document.add_paragraph(f"Год поступления: {student_data[4]}")
        document.add_paragraph(f"Группа: {student_data[5] or '—'}")
        document.add_paragraph()
        
        # Курсы студента
        if courses:
            document.add_heading('Курсы студента', level=1)
            table = document.add_table(rows=1, cols=4)
            table.style = 'Table Grid'
            
            # Заголовки таблицы
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = 'Название курса'
            hdr_cells[1].text = 'Дата начала'
            hdr_cells[2].text = 'Дата окончания'
            hdr_cells[3].text = 'Статус'
            
            # Данные курсов
            for course in courses:
                row_cells = table.add_row().cells
                row_cells[0].text = course[1]
                row_cells[1].text = course[2].strftime("%d.%m.%Y") if course[2] else "—"
                row_cells[2].text = course[3].strftime("%d.%m.%Y") if course[3] else "—"
                row_cells[3].text = course[5] or "—"
            document.add_paragraph()
        
        # Результаты тестов
        if results:
            document.add_heading('Результаты тестов', level=1)
            table = document.add_table(rows=1, cols=6)
            table.style = 'Table Grid'
            
            # Заголовки таблицы
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = 'Тест'
            hdr_cells[1].text = 'Курс'
            hdr_cells[2].text = 'Балл'
            hdr_cells[3].text = 'Макс. балл'
            hdr_cells[4].text = 'Дата оценки'
            hdr_cells[5].text = 'Преподаватель'
            
            # Данные результатов
            for result in results:
                row_cells = table.add_row().cells
                row_cells[0].text = result[0]
                row_cells[1].text = result[2]
                row_cells[2].text = str(result[3])
                row_cells[3].text = str(result[4])
                row_cells[4].text = result[6].strftime("%d.%m.%Y %H:%M")
                row_cells[5].text = f"{result[7]} {result[8]}"
        
        document.save(buffer)
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_student_csv(title, student_data, courses, results, user):
        """Генерация CSV отчета по студенту"""
        buffer = io.BytesIO()
        
        content = f"{title}\n"
        content += f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}\n"
        content += f"Пользователь: {user.get_full_name()}\n\n"
        
        # Информация о студенте
        content += "Информация о студенте:\n"
        content += f"ФИО:,{student_data[0]} {student_data[1]}\n"
        content += f"Email:,{student_data[2]}\n"
        content += f"ID студента:,{student_data[3]}\n"
        content += f"Год поступления:,{student_data[4]}\n"
        content += f"Группа:,{student_data[5] or '—'}\n\n"
        
        # Курсы студента
        if courses:
            content += "Курсы студента:\n"
            content += "Название курса,Дата начала,Дата окончания,Дата зачисления,Статус\n"
            for course in courses:
                content += f"{course[1]},{course[2].strftime('%d.%m.%Y') if course[2] else '—'},{course[3].strftime('%d.%m.%Y') if course[3] else '—'},{course[4].strftime('%d.%m.%Y')},{course[5] or '—'}\n"
            content += "\n"
        
        # Результаты тестов
        if results:
            content += "Результаты тестов:\n"
            content += "Тест,Модуль,Курс,Балл,Макс. балл,Комментарий,Дата оценки,Преподаватель\n"
            for result in results:
                content += f"{result[0]},{result[1]},{result[2]},{result[3]},{result[4]},{result[5] or '—'},{result[6].strftime('%d.%m.%Y %H:%M')},{result[7]} {result[8]}\n"
        
        buffer.write(content.encode('utf-8'))
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_course_pdf(title, course_data, stats, students, user):
        """Генерация PDF отчета по курсу"""
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Заголовок
        title_style = styles['Heading1']
        title_style.alignment = 1
        story.append(Paragraph(title, title_style))
        story.append(Spacer(1, 12))
        
        # Информация о курсе
        story.append(Paragraph("Информация о курсе", styles['Heading2']))
        course_info = [
            ["Название:", course_data[0]],
            ["Описание:", course_data[1] or "—"],
            ["Дата начала:", course_data[2].strftime("%d.%m.%Y")],
            ["Дата окончания:", course_data[3].strftime("%d.%m.%Y") if course_data[3] else "—"],
            ["Кредиты:", str(course_data[4])],
            ["Преподаватель:", f"{course_data[5]} {course_data[6]}"],
        ]
        
        course_table = Table(course_info, colWidths=[150, 300])
        course_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        story.append(course_table)
        story.append(Spacer(1, 12))
        
        # Статистика
        story.append(Paragraph("Статистика курса", styles['Heading2']))
        stats_data = [
            ["Всего студентов:", str(stats[0] or 0)],
            ["Модулей:", str(stats[1] or 0)],
            ["Тестов:", str(stats[2] or 0)],
            ["Средний балл:", f"{stats[3]:.2f}" if stats[3] else "—"],
            ["Максимальный балл:", str(stats[4] or "—")],
            ["Минимальный балл:", str(stats[5] or "—")],
        ]
        
        stats_table = Table(stats_data, colWidths=[150, 100])
        stats_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
        ]))
        story.append(stats_table)
        story.append(Spacer(1, 12))
        
        # Список студентов
        if students:
            story.append(Paragraph("Список студентов", styles['Heading2']))
            student_headers = ["ФИО", "Email", "Дата зачисления", "Пройдено тестов", "Средний балл"]
            student_data = [student_headers]
            
            for student in students:
                student_data.append([
                    f"{student[1]} {student[2]}",
                    student[3],
                    student[4].strftime("%d.%m.%Y"),
                    str(student[5] or 0),
                    f"{student[6]:.2f}" if student[6] else "—"
                ])
            
            student_table = Table(student_data, repeatRows=1)
            student_table.setStyle(TableStyle([
                ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
                ('FONTSIZE', (0, 0), (-1, -1), 8),
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            story.append(student_table)
        
        # Подпись
        story.append(Spacer(1, 20))
        story.append(Paragraph(f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}", styles['Normal']))
        story.append(Paragraph(f"Пользователь: {user.get_full_name()}", styles['Normal']))
        
        doc.build(story)
        buffer.seek(0)
        return buffer, None
    
    @staticmethod
    def _generate_course_excel(title, course_data, stats, students, user):
        """Генерация Excel отчета по курсу"""
        buffer = io.BytesIO()
        
        with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
            # Лист с информацией о курсе
            course_info = pd.DataFrame({
                'Параметр': ['Название', 'Описание', 'Дата начала', 'Дата окончания', 'Кредиты', 'Преподаватель'],
                'Значение': [
                    course_data[0],
                    course_data[1] or "—",
                    course_data[2].strftime("%d.%m.%Y"),
                    course_data[3].strftime("%d.%m.%Y") if course_data[3] else "—",
                    course_data[4],
                    f"{course_data[5]} {course_data[6]}"
                ]
            })
            course_info.to_excel(writer, sheet_name='Информация о курсе', index=False)
            
            # Лист со статистикой
            stats_info = pd.DataFrame({
                'Параметр': ['Всего студентов', 'Модулей', 'Тестов', 'Средний балл', 'Максимальный балл', 'Минимальный балл'],
                'Значение': [
                    stats[0] or 0,
                    stats[1] or 0,
                    stats[2] or 0,
                    f"{stats[3]:.2f}" if stats[3] else "—",
                    stats[4] or "—",
                    stats[5] or "—"
                ]
            })
            stats_info.to_excel(writer, sheet_name='Статистика', index=False)
            
            # Лист со студентами
            if students:
                students_data = []
                for student in students:
                    students_data.append({
                        'Фамилия': student[2],
                        'Имя': student[1],
                        'Email': student[3],
                        'Дата зачисления': student[4].strftime("%d.%m.%Y"),
                        'Пройдено тестов': student[5] or 0,
                        'Средний балл': f"{student[6]:.2f}" if student[6] else "—"
                    })
                
                students_df = pd.DataFrame(students_data)
                students_df.to_excel(writer, sheet_name='Студенты', index=False)
        
        buffer.seek(0)
        return buffer, None
    
    @staticmethod
    def _generate_course_word(title, course_data, stats, students, user):
        """Генерация Word отчета по курсу"""
        buffer = io.BytesIO()
        document = Document()
        
        # Заголовок
        document.add_heading(title, 0)
        document.add_paragraph(f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}")
        document.add_paragraph(f"Пользователь: {user.get_full_name()}")
        document.add_paragraph()
        
        # Информация о курсе
        document.add_heading('Информация о курсе', level=1)
        document.add_paragraph(f"Название: {course_data[0]}")
        document.add_paragraph(f"Описание: {course_data[1] or '—'}")
        document.add_paragraph(f"Дата начала: {course_data[2].strftime('%d.%m.%Y')}")
        document.add_paragraph(f"Дата окончания: {course_data[3].strftime('%d.%m.%Y') if course_data[3] else '—'}")
        document.add_paragraph(f"Кредиты: {course_data[4]}")
        document.add_paragraph(f"Преподаватель: {course_data[5]} {course_data[6]}")
        document.add_paragraph()
        
        # Статистика
        document.add_heading('Статистика курса', level=1)
        document.add_paragraph(f"Всего студентов: {stats[0] or 0}")
        document.add_paragraph(f"Модулей: {stats[1] or 0}")
        document.add_paragraph(f"Тестов: {stats[2] or 0}")
        document.add_paragraph(f"Средний балл: {stats[3]:.2f}" if stats[3] else "Средний балл: —")
        document.add_paragraph(f"Максимальный балл: {stats[4] or '—'}")
        document.add_paragraph(f"Минимальный балл: {stats[5] or '—'}")
        document.add_paragraph()
        
        # Список студентов
        if students:
            document.add_heading('Список студентов', level=1)
            table = document.add_table(rows=1, cols=5)
            table.style = 'Table Grid'
            
            # Заголовки таблицы
            hdr_cells = table.rows[0].cells
            hdr_cells[0].text = 'ФИО'
            hdr_cells[1].text = 'Email'
            hdr_cells[2].text = 'Дата зачисления'
            hdr_cells[3].text = 'Пройдено тестов'
            hdr_cells[4].text = 'Средний балл'
            
            # Данные студентов
            for student in students:
                row_cells = table.add_row().cells
                row_cells[0].text = f"{student[1]} {student[2]}"
                row_cells[1].text = student[3]
                row_cells[2].text = student[4].strftime("%d.%m.%Y")
                row_cells[3].text = str(student[5] or 0)
                row_cells[4].text = f"{student[6]:.2f}" if student[6] else "—"
        
        document.save(buffer)
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_course_csv(title, course_data, stats, students, user):
        """Генерация CSV отчета по курсу"""
        buffer = io.BytesIO()
        
        content = f"{title}\n"
        content += f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}\n"
        content += f"Пользователь: {user.get_full_name()}\n\n"
        
        # Информация о курсе
        content += "Информация о курсе:\n"
        content += f"Название:,{course_data[0]}\n"
        content += f"Описание:,{course_data[1] or '—'}\n"
        content += f"Дата начала:,{course_data[2].strftime('%d.%m.%Y')}\n"
        content += f"Дата окончания:,{course_data[3].strftime('%d.%m.%Y') if course_data[3] else '—'}\n"
        content += f"Кредиты:,{course_data[4]}\n"
        content += f"Преподаватель:,{course_data[5]} {course_data[6]}\n\n"
        
        # Статистика
        content += "Статистика курса:\n"
        content += f"Всего студентов:,{stats[0] or 0}\n"
        content += f"Модулей:,{stats[1] or 0}\n"
        content += f"Тестов:,{stats[2] or 0}\n"
        content += f"Средний балл:,{stats[3]:.2f}\n" if stats[3] else "Средний балл:,—\n"
        content += f"Максимальный балл:,{stats[4] or '—'}\n"
        content += f"Минимальный балл:,{stats[5] or '—'}\n\n"
        
        # Список студентов
        if students:
            content += "Список студентов:\n"
            content += "Фамилия,Имя,Email,Дата зачисления,Пройдено тестов,Средний балл\n"
            for student in students:
                content += f"{student[2]},{student[1]},{student[3]},{student[4].strftime('%d.%m.%Y')},{student[5] or 0},{student[6]:.2f if student[6] else '—'}\n"
        
        buffer.write(content.encode('utf-8'))
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def generate_system_report(format_type, user):
        """Генерация системного отчета с использованием Django ORM"""
        print(f"Generating system report")
        try:
            # Системная статистика
            total_users = CustomUser.objects.count()
            total_students = Student.objects.count()
            total_instructors = Instructor.objects.count()
            total_courses = Course.objects.count()
            total_tests = Test.objects.count()
            total_submissions = Submission.objects.count()
            
            system_data = {
                'total_users': total_users,
                'total_students': total_students,
                'total_instructors': total_instructors,
                'total_courses': total_courses,
                'total_tests': total_tests,
                'total_submissions': total_submissions,
            }
            print(f"System data: {system_data}")
            
            if format_type == 'pdf':
                return ReportGenerator._generate_system_pdf("Системный отчет", system_data, user)
            elif format_type == 'xlsx':
                return ReportGenerator._generate_system_excel("Системный отчет", system_data, user)
            elif format_type == 'docx':
                return ReportGenerator._generate_system_word("Системный отчет", system_data, user)
            elif format_type == 'csv':
                return ReportGenerator._generate_system_csv("Системный отчет", system_data, user)
            else:
                return None, "Неподдерживаемый формат"
                
        except Exception as e:
            print(f"Error in generate_system_report: {str(e)}")
            import traceback
            print(f"Traceback: {traceback.format_exc()}")
            return None, f"Ошибка при генерации отчета: {str(e)}"
    
    @staticmethod
    def _generate_system_pdf(title, system_data, user):
        """Генерация PDF системного отчета"""
        buffer = io.BytesIO()
        doc = SimpleDocTemplate(buffer, pagesize=A4)
        styles = getSampleStyleSheet()
        story = []
        
        # Заголовок
        title_style = styles['Heading1']
        title_style.alignment = 1
        story.append(Paragraph(title, title_style))
        story.append(Spacer(1, 12))
        
        # Системная статистика
        story.append(Paragraph("Системная статистика", styles['Heading2']))
        system_info = [
            ["Всего пользователей:", str(system_data['total_users'])],
            ["Студентов:", str(system_data['total_students'])],
            ["Преподавателей:", str(system_data['total_instructors'])],
            ["Курсов:", str(system_data['total_courses'])],
            ["Тестов:", str(system_data['total_tests'])],
            ["Отправок тестов:", str(system_data['total_submissions'])],
        ]
        
        system_table = Table(system_info, colWidths=[150, 100])
        system_table.setStyle(TableStyle([
            ('FONTNAME', (0, 0), (-1, -1), 'Helvetica'),
            ('FONTSIZE', (0, 0), (-1, -1), 10),
        ]))
        story.append(system_table)
        
        # Подпись
        story.append(Spacer(1, 20))
        story.append(Paragraph(f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}", styles['Normal']))
        story.append(Paragraph(f"Пользователь: {user.get_full_name()}", styles['Normal']))
        
        doc.build(story)
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_system_excel(title, system_data, user):
        """Генерация Excel системного отчета"""
        buffer = io.BytesIO()
        
        with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
            # Лист со статистикой
            stats_info = pd.DataFrame({
                'Параметр': ['Всего пользователей', 'Студентов', 'Преподавателей', 'Курсов', 'Тестов', 'Отправок тестов'],
                'Значение': [
                    system_data['total_users'],
                    system_data['total_students'],
                    system_data['total_instructors'],
                    system_data['total_courses'],
                    system_data['total_tests'],
                    system_data['total_submissions']
                ]
            })
            stats_info.to_excel(writer, sheet_name='Системная статистика', index=False)
        
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_system_word(title, system_data, user):
        """Генерация Word системного отчета"""
        buffer = io.BytesIO()
        document = Document()
        
        document.add_heading(title, 0)
        document.add_paragraph(f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}")
        document.add_paragraph(f"Пользователь: {user.get_full_name()}")
        document.add_paragraph()
        
        document.add_heading('Системная статистика', level=1)
        document.add_paragraph(f"Всего пользователей: {system_data['total_users']}")
        document.add_paragraph(f"Студентов: {system_data['total_students']}")
        document.add_paragraph(f"Преподавателей: {system_data['total_instructors']}")
        document.add_paragraph(f"Курсов: {system_data['total_courses']}")
        document.add_paragraph(f"Тестов: {system_data['total_tests']}")
        document.add_paragraph(f"Отправок тестов: {system_data['total_submissions']}")
        
        document.save(buffer)
        buffer.seek(0)
        return buffer, None

    @staticmethod
    def _generate_system_csv(title, system_data, user):
        """Генерация CSV системного отчета"""
        buffer = io.BytesIO()
        
        content = f"{title}\n"
        content += f"Сгенерировано: {datetime.datetime.now().strftime('%d.%m.%Y %H:%M')}\n"
        content += f"Пользователь: {user.get_full_name()}\n\n"
        
        content += "Системная статистика:\n"
        content += f"Всего пользователей:,{system_data['total_users']}\n"
        content += f"Студентов:,{system_data['total_students']}\n"
        content += f"Преподавателей:,{system_data['total_instructors']}\n"
        content += f"Курсов:,{system_data['total_courses']}\n"
        content += f"Тестов:,{system_data['total_tests']}\n"
        content += f"Отправок тестов:,{system_data['total_submissions']}\n"
        
        buffer.write(content.encode('utf-8'))
        buffer.seek(0)
        return buffer, None
    
def save_report_file(file_buffer, filename):
    """Сохраняет файл отчета в медиа-папку и возвращает путь"""
    reports_dir = os.path.join(settings.MEDIA_ROOT, 'reports')
    print(f"Creating directory: {reports_dir}")
    os.makedirs(reports_dir, exist_ok=True)
    
    file_path = os.path.join('reports', filename)
    full_path = os.path.join(settings.MEDIA_ROOT, file_path)
    print(f"Saving file to: {full_path}")
    
    with open(full_path, 'wb') as f:
        f.write(file_buffer.getvalue())
    
    # Проверим, что файл создался
    if os.path.exists(full_path):
        print(f"File successfully saved: {full_path}, size: {os.path.getsize(full_path)}")
    else:
        print(f"ERROR: File was not created: {full_path}")
    
    return file_path
