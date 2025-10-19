from django.db import migrations, models

class Migration(migrations.Migration):

    dependencies = [
        ('exams', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='examquestion',
            name='section',
            field=models.CharField(max_length=255, blank=True, default=''),
        ),
    ]
