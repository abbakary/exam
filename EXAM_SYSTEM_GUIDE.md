# Drevas Exam System - Complete Guide

A comprehensive exam creation and management system with support for multiple question types, sections, and professional UI/UX.

## Features

### For Trainers
- **Create Exams**: Build complete exam papers with multiple questions
- **Multiple Question Types**:
  - Multiple Choice (MCQ)
  - True/False
  - Short Answer
  - Essay Questions
- **Section Organization**: Group questions into logical sections
- **Flexible Grading**: Set custom marks per question
- **Exam Configuration**:
  - Duration (in minutes)
  - Total marks
  - Passing percentage
  - Exam description and instructions
- **Assign Exams**: Bulk assign exams to multiple trainees (Drevas)
- **Set Due Dates**: Assign deadlines for exam completion
- **PDF Generation**: Generate exam papers as PDFs
- **View Statistics**: See question count, total marks, and assignments

### For Students (Drevas)
- **Take Exams**: Professional exam interface
- **Timer**: Real-time countdown with warnings
- **Different Question Formats**: Answer MCQ, True/False, short answers, or essays
- **Save Answers**: Answers are saved as they complete the form
- **Clear Instructions**: Read exam guidelines and instructions
- **Submit Exam**: Submit answers when ready

## How to Use

### Creating an Exam

#### Step 1: Navigate to Exam Creation
1. Go to **Exams** → **Create Exam** in the sidebar
2. Click the **Create New Exam** button

#### Step 2: Fill Exam Information
In the **Exam Information** section, provide:

- **Exam Title** (Required): e.g., "Commercial Truck Driver License Exam"
- **Subject** (Optional): e.g., "Vehicle Inspection & Safety"
- **Training Session** (Required): Select the session this exam belongs to
- **Maximum Marks** (Required): Total marks for the exam (default: 100)
- **Duration** (Required): Time limit in minutes (default: 60)
- **Passing Percentage** (Required): Minimum percentage to pass (default: 40%)
- **Description** (Optional): Add instructions or guidelines for students

#### Step 3: Add Sections and Questions

1. **Add First Section**: Click **Add Section** button
2. **Name the Section**: Enter section title (e.g., "Section 1: Vehicle Inspection & Safety")
3. **Add Questions**: Click **Add Question** button under the section
4. **Fill Question Details**:
   - **Question Text**: The full question
   - **Question Type**: Choose from:
     - **Short Answer**: Student types 1-2 lines response
     - **Essay**: Student writes longer response
     - **Multiple Choice**: Select one correct option
     - **True/False**: Choose True or False
   - **Marks**: Points for this question
   - **Correct Answer**: The right answer (e.g., "A", "True")
   - **Options**: For MCQ/True-False, provide options as JSON

#### Step 4: Format Options (For MCQ/True-False)

**Multiple Choice Example**:
```
["A: 1/32 inch", "B: 2/32 inch", "C: 4/32 inch", "D: 6/32 inch"]
```

**True/False Example**:
```
["True", "False"]
```

#### Step 5: Add More Questions/Sections
- Click **Add Question** to add more questions to a section
- Click **Add Section** to create new sections
- Use **Remove** buttons to delete questions or sections

#### Step 6: Submit the Exam
- Review the statistics (Total Questions, Marks, Sections)
- Click **Create Exam** to save

### Statistics Display

The exam builder shows real-time statistics:
- **Total Questions**: Count of all questions
- **Total Marks**: Sum of all question marks
- **Sections**: Number of sections

### Exam Management

#### View Exam Details
1. Go to **Exams** → **Exam List**
2. Click **View** on any exam card
3. See all questions organized by section
4. Switch to **Assignments** tab to see which students have been assigned

#### Edit an Exam
1. In exam details, click **Edit**
2. Modify any information or questions
3. Save changes

#### Assign Exam to Students
1. In exam details, click **Assign to Drevas**
2. **Search** for specific students by name or ID
3. **Select** students using checkboxes
4. Click **Select All Visible** to select all visible students
5. **Set Due Date** (optional)
6. Click **Assign to Selected**

#### Generate PDF Exam Paper
1. Go to exam details
2. In **Assignments** tab, click **PDF** button
3. Download the generated exam paper

### Different Question Types Explained

#### 1. Multiple Choice (MCQ)
- Student selects ONE correct answer
- Options: ["A: Option 1", "B: Option 2", "C: Option 3", "D: Option 4"]
- Correct Answer: "A" (or the letter)
- Marks: 1-10 (configurable)

**Example**:
```
Question: What is the minimum tire tread depth?
Options: ["A: 1/32 inch", "B: 2/32 inch", "C: 4/32 inch", "D: 6/32 inch"]
Correct Answer: B
Marks: 1
```

#### 2. True/False
- Student chooses True or False
- Options: ["True", "False"]
- Correct Answer: "True" or "False"
- Marks: 1

**Example**:
```
Question: Alcohol evaporators are used to remove moisture from the air system.
Correct Answer: True
Marks: 1
```

#### 3. Short Answer
- Student types a brief response (1-2 lines)
- No options needed
- Can accept multiple correct answers
- Marks: 1-5

**Example**:
```
Question: What is the minimum tread depth requirement?
Correct Answer: 2/32 inch
Marks: 2
```

#### 4. Essay
- Student writes a longer response
- Manual grading required
- No options needed
- Marks: 5-20

**Example**:
```
Question: Explain the importance of proper brake adjustment in commercial vehicles.
Marks: 10
```

## Best Practices

### Exam Design
1. **Mix Question Types**: Use variety to test different skills
2. **Logical Sections**: Group related questions together
3. **Progressive Difficulty**: Start with easier questions
4. **Clear Language**: Write questions that are easy to understand
5. **Appropriate Time**: Allocate 1-2 minutes per question

### Creating Questions
1. **Be Specific**: Avoid ambiguous wording
2. **Use Options**: MCQ options should be plausible but distinct
3. **Single Answer**: Each MCQ should have ONE clear correct answer
4. **Proofread**: Check spelling and grammar
5. **Consistent Formatting**: Use consistent option labels (A, B, C, D)

### Grading
1. **Weight Appropriately**: Give more marks to harder questions
2. **Total to 100**: Typically design exams to total 100 marks
3. **Passing Score**: Set reasonable passing percentage (40-50%)
4. **Time Allocation**: 60 minutes for 50 questions (~1 min per question)

### Students Taking Exams
1. **Read Instructions**: Always read exam instructions carefully
2. **Manage Time**: Watch the timer, allocate time per question
3. **Answer All**: Try to answer all questions, even if uncertain
4. **Review**: Review answers before submitting if time permits
5. **Submit Once**: Once submitted, answers cannot be changed

## Example Exam Structure

### Commercial Truck Driver License Exam
**Duration**: 60 minutes  
**Total Marks**: 100  
**Passing %**: 40%

**Section 1: Vehicle Inspection & Safety** (30 marks)
- Q1: What is minimum tire tread depth? (MCQ, 1 mark)
- Q2: How to verify brake adjustment? (MCQ, 1 mark)
- Q3: Purpose of alcohol evaporator? (MCQ, 1 mark)
- ... more questions ...

**Section 2: Driving & Operations** (35 marks)
- Q4: Right turn technique? (MCQ, 1 mark)
- Q5: What is off-tracking? (MCQ, 1 mark)
- Q6: Backing safety practices? (True/False, 1 mark)
- ... more questions ...

**Section 3: Regulations & Compliance** (35 marks)
- Q7: Permitted driving hours? (Short Answer, 2 marks)
- Q8: Off-duty requirements? (Short Answer, 2 marks)
- Q9: DVIR requirements? (Essay, 5 marks)
- ... more questions ...

## Troubleshooting

### Issues with JSON Options
**Error**: "Options must be valid JSON"
- **Fix**: Ensure options are in correct format
- **Example**: `["A","B","C","D"]` (not `[A,B,C,D]`)

### Missing Required Fields
**Error**: "This field is required"
- **Fix**: Fill in all marked required fields
- **Required fields**: Title, Session, at least one question

### Timer Issues
**Problem**: Timer not working
- **Fix**: Check browser console for JavaScript errors
- **Note**: Timer resets if you refresh the page

### PDF Generation Fails
**Problem**: Cannot download exam paper
- **Fix**: Ensure exam has at least one question
- **Fix**: Check file permissions in system

## Data Structure

### Question JSON Format
```json
{
  "id": 1,
  "exam_id": 1,
  "question_number": 1,
  "question_text": "What is the minimum tire tread depth?",
  "question_type": "mcq",
  "section": "Section 1: Vehicle Inspection",
  "marks": 1,
  "options": ["A: 1/32 inch", "B: 2/32 inch", "C: 4/32 inch", "D: 6/32 inch"],
  "correct_answer": "B",
  "created_at": "2024-01-15T10:30:00Z"
}
```

## API Reference

### Exam Creation
- **URL**: `/exams/create/`
- **Method**: POST
- **Required Fields**: title, training_session, duration_minutes, passing_percentage
- **Optional Fields**: subject, description, max_marks

### Exam Assignment
- **URL**: `/exams/<exam_id>/assign/`
- **Method**: POST
- **Required**: drevas (list of IDs), exam_id
- **Optional**: due_date

### Generate PDF
- **URL**: `/exams/assignment/<assignment_id>/pdf/`
- **Method**: GET
- **Returns**: PDF file

## Technical Details

### Supported Databases
- PostgreSQL (Recommended)
- MySQL
- SQLite (Development only)

### Required Packages
- Django 3.2+
- django-crispy-forms
- reportlab (for PDF generation)

### Browser Support
- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers supported

## Future Enhancements

- Image support in questions
- Code snippet questions
- Exam templates
- Question bank
- Randomized question order
- Proctoring features
- Auto-saving during exam
- Offline exam mode
- Analytics and reporting
- Integration with Canvas/Moodle

## Support

For issues or questions:
1. Check this documentation
2. Review the Troubleshooting section
3. Contact system administrator
4. Check browser console for errors

---

**Last Updated**: January 2024  
**Version**: 1.0
