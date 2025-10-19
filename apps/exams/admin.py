from django.contrib import admin
from django.utils.html import format_html
from .models import Exam, ExamQuestion, ExamAssignment

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    """Enhanced admin for Exam model with better organization and insights."""
    list_display = (
        'title',
        'training_session',
        'subject',
        'question_count',
        'total_marks_display',
        'duration_display',
        'created_at'
    )
    list_filter = ('training_session', 'created_at', 'question_type')
    search_fields = ('title', 'subject', 'description')
    readonly_fields = ('created_at', 'updated_at', 'get_question_count', 'get_total_marks')

    fieldsets = (
        ('Exam Information', {
            'fields': ('title', 'subject', 'training_session', 'description'),
            'classes': ('wide',)
        }),
        ('Settings', {
            'fields': (
                'max_marks',
                'duration_minutes',
                'passing_percentage'
            ),
            'description': 'Configure exam duration, marks, and passing criteria'
        }),
        ('Statistics', {
            'fields': ('get_question_count', 'get_total_marks'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def question_count(self, obj):
        """Display question count with color."""
        count = obj.get_question_count()
        color = 'green' if count > 0 else 'red'
        return format_html(
            '<span style="color: {}; font-weight: bold;">{} questions</span>',
            color,
            count
        )
    question_count.short_description = 'Questions'

    def total_marks_display(self, obj):
        """Display total marks."""
        return f"{obj.get_total_marks()} / {obj.max_marks}"
    total_marks_display.short_description = 'Marks'

    def duration_display(self, obj):
        """Display duration in minutes."""
        return f"{obj.duration_minutes} min"
    duration_display.short_description = 'Duration'

    def get_question_count(self, obj):
        """Get question count (readonly field)."""
        return obj.get_question_count()
    get_question_count.short_description = 'Total Questions'

    def get_total_marks(self, obj):
        """Get total marks (readonly field)."""
        return obj.get_total_marks()
    get_total_marks.short_description = 'Total Marks'

    ordering = ('-created_at',)

@admin.register(ExamQuestion)
class ExamQuestionAdmin(admin.ModelAdmin):
    """Enhanced admin for Exam Questions with better filtering."""
    list_display = (
        'exam',
        'question_number',
        'question_type_badge',
        'marks',
        'section',
        'has_options'
    )
    list_filter = ('exam__training_session', 'exam', 'question_type', 'section')
    search_fields = ('exam__title', 'question_text', 'section')
    readonly_fields = ('created_at',)

    fieldsets = (
        ('Question Information', {
            'fields': (
                'exam',
                'section',
                'question_number',
                'question_text'
            ),
            'classes': ('wide',)
        }),
        ('Question Type & Grading', {
            'fields': (
                'question_type',
                'marks',
                'correct_answer'
            )
        }),
        ('Options (for MCQ/True-False)', {
            'fields': ('options',),
            'classes': ('wide',),
            'description': 'Enter as JSON array: ["A: Option 1", "B: Option 2", "C: Option 3", "D: Option 4"]'
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    def question_type_badge(self, obj):
        """Display question type as a colored badge."""
        colors = {
            'mcq': 'blue',
            'true_false': 'green',
            'short_answer': 'orange',
            'essay': 'purple'
        }
        color = colors.get(obj.question_type, 'gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; '
            'border-radius: 3px; font-weight: bold;">{}</span>',
            color,
            obj.get_question_type_display()
        )
    question_type_badge.short_description = 'Type'

    def has_options(self, obj):
        """Show if question has options."""
        if obj.options:
            return format_html('<span style="color: green;">✓ Has options</span>')
        elif obj.question_type in ['mcq', 'true_false']:
            return format_html('<span style="color: red;">✗ Missing options</span>')
        return format_html('<span style="color: gray;">N/A</span>')
    has_options.short_description = 'Options'

    ordering = ('exam', 'question_number')

@admin.register(ExamAssignment)
class ExamAssignmentAdmin(admin.ModelAdmin):
    """Enhanced admin for Exam Assignments with better insights."""
    list_display = (
        'exam',
        'dreva_display',
        'status_badge',
        'due_date_display',
        'assigned_date'
    )
    list_filter = ('status', 'exam__training_session', 'assigned_date', 'due_date')
    search_fields = ('exam__title', 'dreva__first_name', 'dreva__last_name')
    readonly_fields = ('assigned_date',)

    fieldsets = (
        ('Assignment Information', {
            'fields': ('exam', 'dreva', 'status')
        }),
        ('Dates', {
            'fields': ('assigned_date', 'due_date')
        }),
        ('Exam Paper', {
            'fields': ('exam_paper_pdf',),
            'classes': ('collapse',)
        }),
    )

    def dreva_display(self, obj):
        """Display dreva name with link."""
        return f"{obj.dreva.first_name} {obj.dreva.last_name}"
    dreva_display.short_description = 'Student'

    def status_badge(self, obj):
        """Display status as a colored badge."""
        colors = {
            'pending': '#fbbf24',
            'completed': '#10b981',
            'marked': '#3b82f6'
        }
        color = colors.get(obj.status, '#gray')
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 10px; '
            'border-radius: 3px; font-weight: bold;">{}</span>',
            color,
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'

    def due_date_display(self, obj):
        """Display due date with highlighting if overdue."""
        from django.utils import timezone
        if not obj.due_date:
            return '—'

        is_overdue = obj.due_date < timezone.now().date() and obj.status == 'pending'
        color = 'red' if is_overdue else 'black'
        return format_html(
            '<span style="color: {};">{}</span>',
            color,
            obj.due_date.strftime('%Y-%m-%d')
        )
    due_date_display.short_description = 'Due Date'

    ordering = ('-assigned_date',)
