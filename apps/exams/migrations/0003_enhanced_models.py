from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('exams', '0002_examquestion_section'),
    ]

    operations = [
        migrations.AlterField(
            model_name='exam',
            name='description',
            field=models.TextField(blank=True, help_text='Add instructions, guidelines, or additional information', null=True),
        ),
        migrations.AlterField(
            model_name='exam',
            name='duration_minutes',
            field=models.IntegerField(default=60, validators=[MinValueValidator(1)]),
        ),
        migrations.AlterField(
            model_name='exam',
            name='max_marks',
            field=models.IntegerField(default=100, validators=[MinValueValidator(1)]),
        ),
        migrations.AlterField(
            model_name='exam',
            name='passing_percentage',
            field=models.IntegerField(default=40, validators=[MinValueValidator(0), MaxValueValidator(100)]),
        ),
        migrations.AlterField(
            model_name='exam',
            name='subject',
            field=models.CharField(blank=True, help_text='Subject or topic of the exam (optional)', max_length=255),
        ),
        migrations.AlterField(
            model_name='exam',
            name='title',
            field=models.CharField(help_text='Enter the exam title', max_length=255),
        ),
        migrations.AddIndex(
            model_name='exam',
            index=models.Index(fields=['training_session'], name='exams_exam_training_idx'),
        ),
        migrations.AlterField(
            model_name='examquestion',
            name='correct_answer',
            field=models.CharField(blank=True, help_text='The correct answer (e.g., "A" for MCQ, "True" for True/False)', max_length=255, null=True),
        ),
        migrations.AlterField(
            model_name='examquestion',
            name='marks',
            field=models.IntegerField(default=1, help_text='Points awarded for this question', validators=[MinValueValidator(1)]),
        ),
        migrations.AlterField(
            model_name='examquestion',
            name='question_number',
            field=models.IntegerField(help_text='Question sequence number', validators=[MinValueValidator(1)]),
        ),
        migrations.AlterField(
            model_name='examquestion',
            name='question_text',
            field=models.TextField(help_text='The full question text/prompt'),
        ),
        migrations.AlterField(
            model_name='examquestion',
            name='question_type',
            field=models.CharField(choices=[('short_answer', 'Short Answer'), ('essay', 'Essay'), ('mcq', 'Multiple Choice'), ('true_false', 'True/False')], default='short_answer', help_text='Select the type of question', max_length=20),
        ),
        migrations.AlterField(
            model_name='examquestion',
            name='section',
            field=models.CharField(blank=True, default='', help_text='Section or category (e.g., Section 1: Vehicle Inspection)', max_length=255),
        ),
        migrations.AlterField(
            model_name='examquestion',
            name='options',
            field=models.JSONField(blank=True, help_text='For MCQ/True-False: JSON array like ["A","B","C","D"] or ["True","False"]', null=True),
        ),
        migrations.AddIndex(
            model_name='examquestion',
            index=models.Index(fields=['exam', 'question_number'], name='exams_examquestion_exam_qnum_idx'),
        ),
    ]
