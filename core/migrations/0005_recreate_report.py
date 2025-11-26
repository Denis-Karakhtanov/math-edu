# core/migrations/0005_recreate_report.py
from django.db import migrations, models
import django.db.models.deletion
from django.conf import settings

class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_alter_choice_choice_id'),
    ]

    operations = [
        # Удаляем таблицу
        migrations.RunSQL("DROP TABLE IF EXISTS report;"),
        
        # Создаем заново с правильной структурой
        migrations.CreateModel(
            name='Report',
            fields=[
                ('report_id', models.CharField(max_length=36, primary_key=True, serialize=False)),
                ('title', models.CharField(default='Без названия', max_length=255)),
                ('report_type', models.CharField(choices=[('course', 'Отчет по курсу'), ('student', 'Отчет по студенту'), ('test', 'Отчет по тесту'), ('system', 'Системный отчет')], default='course', max_length=20)),
                ('format', models.CharField(choices=[('pdf', 'PDF'), ('xlsx', 'Excel'), ('docx', 'Word'), ('csv', 'CSV')], max_length=10)),
                ('generated_at', models.DateTimeField(auto_now_add=True)),
                ('file_path', models.CharField(blank=True, max_length=255, null=True)),
                ('course', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.course')),
                ('generated_by', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
                ('student', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.student')),
                ('test', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, to='core.test')),
            ],
            options={
                'db_table': 'report',
            },
        ),
    ]
    