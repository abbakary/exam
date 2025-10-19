from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.db.models import Q, Prefetch
from django.core.files.base import ContentFile
from django.views.decorators.http import require_POST
from apps.core.models import UserRole
from apps.drevas.models import Dreva, TrainingSession
from .models import Exam, ExamQuestion, ExamAssignment
from .forms import ExamForm, ExamQuestionFormSet, ExamAssignmentForm, BulkExamAssignmentForm
from .utils import generate_exam_paper_pdf
import json

@login_required
def exam_list_view(request):
    """List all exams for the organization with filtering and search."""
    try:
        user_role = request.user.role
        organization = user_role.organization
    except UserRole.DoesNotExist:
        return redirect('core:login')

    exams = Exam.objects.filter(training_session__organization=organization).prefetch_related(
        'examquestion_set'
    )

    # Filter by session
    session_id = request.GET.get('session')
    if session_id:
        exams = exams.filter(training_session_id=session_id)

    # Search
    search = request.GET.get('search')
    if search:
        exams = exams.filter(
            Q(title__icontains=search) |
            Q(subject__icontains=search) |
            Q(description__icontains=search)
        )

    sessions = TrainingSession.objects.filter(organization=organization).order_by('name')

    context = {
        'exams': exams,
        'sessions': sessions,
        'selected_session': session_id,
    }
    return render(request, 'exams/exam_list.html', context)

@login_required
def exam_detail_view(request, exam_id):
    """Display exam details with all questions grouped by section."""
    try:
        user_role = request.user.role
        organization = user_role.organization
    except UserRole.DoesNotExist:
        return redirect('core:login')

    exam = get_object_or_404(
        Exam,
        id=exam_id,
        training_session__organization=organization
    )

    questions = ExamQuestion.objects.filter(exam=exam).order_by('section', 'question_number')
    assignments = ExamAssignment.objects.filter(exam=exam).select_related(
        'dreva'
    ).order_by('-assigned_date')

    context = {
        'exam': exam,
        'questions': questions,
        'assignments': assignments,
        'total_assignments': assignments.count(),
        'total_questions': questions.count(),
        'total_marks': exam.get_total_marks(),
    }
    return render(request, 'exams/exam_detail.html', context)

@login_required
def exam_create_view(request):
    """Create a new exam with multiple questions and sections."""
    try:
        user_role = request.user.role
        if not user_role.is_trainer() and not user_role.is_admin():
            return redirect('core:dashboard')
        organization = user_role.organization
    except UserRole.DoesNotExist:
        return redirect('core:login')

    if request.method == 'POST':
        form = ExamForm(request.POST)
        formset = ExamQuestionFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            exam = form.save()

            # Process formset data
            for form_instance in formset.forms:
                if form_instance.cleaned_data.get('question_text'):
                    question = form_instance.save(commit=False)
                    question.exam = exam

                    # Handle options as JSON
                    options = form_instance.cleaned_data.get('options', '')
                    if options:
                        try:
                            if isinstance(options, str):
                                import json
                                question.options = json.loads(options)
                            else:
                                question.options = options
                        except (json.JSONDecodeError, ValueError):
                            question.options = None

                    question.save()

            return redirect('exams:exam_detail', exam_id=exam.id)
    else:
        form = ExamForm()
        form.fields['training_session'].queryset = TrainingSession.objects.filter(
            organization=organization
        ).order_by('name')
        formset = ExamQuestionFormSet()

    context = {
        'form': form,
        'formset': formset,
        'action': 'Create'
    }
    return render(request, 'exams/exam_form.html', context)

@login_required
def exam_assign_view(request, exam_id):
    """Assign exam to drevas."""
    try:
        user_role = request.user.role
        if not user_role.is_trainer() and not user_role.is_admin():
            return redirect('core:dashboard')
        organization = user_role.organization
    except UserRole.DoesNotExist:
        return redirect('core:login')
    
    exam = get_object_or_404(Exam, id=exam_id, training_session__organization=organization)
    
    # Get drevas from the training session
    drevas = Dreva.objects.filter(
        organization=organization,
        sessionenrollment__training_session=exam.training_session
    ).distinct()
    
    if request.method == 'POST':
        form = BulkExamAssignmentForm(request.POST, drevas_queryset=drevas)
        if form.is_valid():
            for dreva in form.cleaned_data['drevas']:
                ExamAssignment.objects.get_or_create(
                    exam=exam,
                    dreva=dreva,
                    defaults={'due_date': form.cleaned_data.get('due_date')}
                )
            return redirect('exams:exam_detail', exam_id=exam.id)
    else:
        form = BulkExamAssignmentForm(drevas_queryset=drevas)
    
    context = {
        'exam': exam,
        'form': form,
    }
    return render(request, 'exams/exam_assign.html', context)

@login_required
def exam_take_view(request, assignment_id):
    """Allow a student to take an exam."""
    try:
        user_role = request.user.role
        organization = user_role.organization
    except UserRole.DoesNotExist:
        return redirect('core:login')

    assignment = get_object_or_404(
        ExamAssignment,
        id=assignment_id,
        exam__training_session__organization=organization
    )

    exam = assignment.exam
    questions = ExamQuestion.objects.filter(exam=exam).order_by('section', 'question_number')

    if request.method == 'POST':
        # Process exam submission
        student_name = request.POST.get('name', '')
        student_id = request.POST.get('id', '')
        email = request.POST.get('email', '')

        # Collect answers
        answers = {}
        for question in questions:
            answer_key = f'q{question.id}'
            answer = request.POST.get(answer_key, '').strip()
            if answer:
                answers[question.id] = {
                    'answer': answer,
                    'question_type': question.question_type,
                    'question_text': question.question_text,
                }

        # TODO: Save answers to database (create ExamResponse model if needed)
        # For now, show success message
        context = {
            'success': True,
            'exam': exam,
            'student_name': student_name,
            'answers_submitted': len(answers),
            'total_questions': questions.count(),
        }
        return render(request, 'exams/exam_submitted.html', context)

    context = {
        'exam': exam,
        'assignment': assignment,
        'questions': questions,
    }
    return render(request, 'exams/exam_take.html', context)

@login_required
def generate_exam_paper_view(request, assignment_id):
    """Generate PDF exam paper for a dreva."""
    try:
        user_role = request.user.role
        organization = user_role.organization
    except UserRole.DoesNotExist:
        return redirect('core:login')

    assignment = get_object_or_404(
        ExamAssignment,
        id=assignment_id,
        exam__training_session__organization=organization
    )

    pdf_bytes = generate_exam_paper_pdf(assignment)

    # Save PDF to assignment if not already saved or if regeneration is desired
    filename = f"exam_{assignment.dreva.driver_id}_{assignment.exam.id}.pdf"
    assignment.exam_paper_pdf.save(filename, ContentFile(pdf_bytes), save=True)

    response = HttpResponse(pdf_bytes, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    return response
