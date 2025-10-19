import random
import string
from datetime import timedelta
from django.utils import timezone
from apps.core.models import Organization
from apps.drevas.models import Dreva, TrainingSession, SessionEnrollment
from apps.exams.models import Exam, ExamQuestion, ExamAssignment
from apps.marking.models import ExamResult


def _random_name():
    first = [
        'John','Jane','Alex','Sam','Chris','Taylor','Jordan','Morgan','Cameron','Dana',
        'Riley','Casey','Jamie','Avery','Quinn','Parker','Rowan','Hayden','Reese','Skyler'
    ]
    last = [
        'Smith','Johnson','Williams','Brown','Jones','Garcia','Miller','Davis','Rodriguez','Martinez',
        'Hernandez','Lopez','Gonzalez','Wilson','Anderson','Thomas','Taylor','Moore','Jackson','Martin'
    ]
    return f"{random.choice(first)} {random.choice(last)}"


def _random_phone():
    return f"+255 {random.randint(600,799)} {random.randint(100000,999999)}"


def _unique_driver_id(ix):
    return f"DRV{ix:04d}"


def create_sample_data(total_drevas: int = 30) -> dict:
    """Create sample data across the system for demos.
    Idempotent where possible (won't duplicate by driver_id/exam keys).
    Returns counts of created entities.
    """
    org, _ = Organization.objects.get_or_create(name='Sample Organization', defaults={
        'address': '123 Demo Street', 'phone': '+255 700 000 000', 'email': 'info@example.com'
    })

    # Sessions
    today = timezone.now().date()
    s1, _ = TrainingSession.objects.get_or_create(
        name='Intro Safety', period='2025-Q1', start_date=today - timedelta(days=60), end_date=today + timedelta(days=30),
        organization=org,
        defaults={'description': 'Foundational safety session'},
    )
    s2, _ = TrainingSession.objects.get_or_create(
        name='Advanced Handling', period='2025-Q2', start_date=today - timedelta(days=15), end_date=today + timedelta(days=75),
        organization=org,
        defaults={'description': 'Advanced skills for heavy vehicles'},
    )

    # Exams per session
    e1, _ = Exam.objects.get_or_create(
        title='Safety Basics', subject='Safety', training_session=s1, defaults={'max_marks': 100, 'duration_minutes': 60, 'passing_percentage': 40}
    )
    e2, _ = Exam.objects.get_or_create(
        title='Traffic Rules', subject='Regulations', training_session=s1, defaults={'max_marks': 100, 'duration_minutes': 60, 'passing_percentage': 50}
    )
    e3, _ = Exam.objects.get_or_create(
        title='Vehicle Control', subject='Handling', training_session=s2, defaults={'max_marks': 100, 'duration_minutes': 90, 'passing_percentage': 45}
    )

    def ensure_questions(exam):
        if exam.examquestion_set.count() >= 5:
            return
        # 5 questions with mixed types
        ExamQuestion.objects.get_or_create(exam=exam, question_number=1, defaults={
            'question_text': 'List three core safety checks before starting the engine.', 'question_type': 'short_answer', 'marks': 10,
        })
        ExamQuestion.objects.get_or_create(exam=exam, question_number=2, defaults={
            'question_text': 'Seat belts are mandatory for all passengers.', 'question_type': 'true_false', 'marks': 10, 'correct_answer': 'True',
        })
        ExamQuestion.objects.get_or_create(exam=exam, question_number=3, defaults={
            'question_text': 'Choose correct speed limit in urban area.', 'question_type': 'mcq', 'marks': 10,
            'options': ['30 km/h','50 km/h','80 km/h','100 km/h'], 'correct_answer': '50 km/h'
        })
        ExamQuestion.objects.get_or_create(exam=exam, question_number=4, defaults={
            'question_text': 'Explain ABS and its benefits.', 'question_type': 'essay', 'marks': 30,
        })
        ExamQuestion.objects.get_or_create(exam=exam, question_number=5, defaults={
            'question_text': 'Calculate stopping distance given speed and road condition.', 'question_type': 'short_answer', 'marks': 40,
        })

    for ex in (e1, e2, e3):
        ensure_questions(ex)

    created_drevas = 0
    created_enroll = 0
    created_assign = 0
    created_results = 0

    sessions = [s1, s2]
    exams_by_session = {s1.id: [e1, e2], s2.id: [e3]}

    # Create drivers
    start_index = Dreva.objects.filter(organization=org).count()
    target = max(total_drevas - start_index, 0)

    for i in range(start_index + 1, start_index + target + 1):
        driver_id = _unique_driver_id(i)
        dreva, created = Dreva.objects.get_or_create(
            driver_id=driver_id, organization=org,
            defaults={
                'full_name': _random_name(),
                'phone': _random_phone(),
                'email': f"{driver_id.lower()}@example.com",
                'status': 'in_training',
            }
        )
        if created:
            created_drevas += 1

        # Enroll into a session
        sess = random.choice(sessions)
        _, se_created = SessionEnrollment.objects.get_or_create(dreva=dreva, training_session=sess)
        if se_created:
            created_enroll += 1

        # Assign exams from that session
        for ex in exams_by_session[sess.id]:
            assign, a_created = ExamAssignment.objects.get_or_create(exam=ex, dreva=dreva)
            if a_created:
                created_assign += 1
            # Create result with random marks distribution
            if not ExamResult.objects.filter(dreva=dreva, exam=ex).exists():
                total = ex.max_marks
                obtained = random.randint(int(0.3*total), total)  # 30%..100%
                result = ExamResult.objects.create(
                    dreva=dreva,
                    exam=ex,
                    obtained_marks=obtained,
                    total_marks=total,
                    exam_date=timezone.now() - timedelta(days=random.randint(1, 45)),
                    marked_by='Trainer Bot',
                    remarks='Auto-generated sample result.',
                )
                created_results += 1

    return {
        'organization': org.name,
        'drevas_created': created_drevas,
        'enrollments_created': created_enroll,
        'assignments_created': created_assign,
        'results_created': created_results,
        'total_drevas': Dreva.objects.filter(organization=org).count(),
    }
