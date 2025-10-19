# Exam System - Quick Start Guide

Get up and running with the Drevas Exam System in 5 minutes!

## Prerequisites
- Django application running
- Database configured
- User accounts created
- Training sessions created

## 5-Minute Setup

### Step 1: Run Migration (1 minute)
```bash
python manage.py migrate exams
```

This creates the enhanced database schema with validators and indexes.

### Step 2: Login as Trainer (1 minute)
- Login to the Drevas platform
- Ensure your user role is "Trainer" or "Admin"

### Step 3: Navigate to Exam Creation (1 minute)
1. Click **Exams** in the sidebar
2. Click **Create Exam**

### Step 4: Create Your First Exam (2 minutes)

**Fill in Basic Info:**
- **Title**: "Truck Driver License Exam"
- **Subject**: "Commercial Driving"
- **Training Session**: Select your session
- **Duration**: 60 minutes
- **Max Marks**: 100
- **Passing %**: 40%

**Add Questions:**
1. Click **Add Section**
2. Enter: "Section 1: Vehicle Safety"
3. Click **Add First Question**
4. Fill in:
   - Question: "What's the minimum tire tread depth?"
   - Type: Multiple Choice
   - Marks: 1
   - Options: `["A: 1/32 inch", "B: 2/32 inch", "C: 4/32 inch", "D: 6/32 inch"]`
   - Correct Answer: B

5. Click **Create Exam**

### Step 5: Assign to Students (1 minute)
1. Click **Assign to Drevas**
2. Select student(s)
3. Set due date (optional)
4. Click **Assign to Selected**

## Next: Student Takes Exam

### For Student:
1. Login to platform
2. Navigate to assigned exam
3. Click **Take Exam**
4. Answer all questions
5. Click **Submit Exam**

## Common Tasks

### Create MCQ Question
```
Question: Which is correct?
Type: Multiple Choice
Options: ["A: First", "B: Second", "C: Third", "D: Fourth"]
Marks: 1
Correct Answer: A
```

### Create True/False Question
```
Question: Brakes must be adjusted regularly?
Type: True/False
Marks: 1
Correct Answer: True
```

### Create Short Answer
```
Question: What's the minimum tread depth?
Type: Short Answer
Marks: 2
Correct Answer: 2/32 inch
```

### Create Essay Question
```
Question: Explain brake system maintenance?
Type: Essay
Marks: 10
(Manually graded)
```

## Tips & Tricks

### Time Allocation
- 60 minutes = ~1 minute per question
- 45 minutes = 45 questions max
- Adjust based on difficulty

### Question Distribution
- 50% MCQ (easy to grade)
- 30% Short Answer (balanced)
- 20% Essay (deeper understanding)

### Grading Strategy
- MCQ: 1-2 marks each
- Short Answer: 2-5 marks each
- Essay: 5-20 marks each
- Total: 100 marks recommended

### Student Names in Options
Include descriptive labels:
- ✅ "A: 1/32 inch" (Good)
- ❌ "A" (Too vague)

### Section Naming
Use clear hierarchies:
- ✅ "Section 1: Vehicle Inspection & Safety"
- ❌ "Questions 1-5"

## Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Submit Form | Ctrl+Enter |
| Reset Form | Ctrl+R |
| Add Section | Ctrl+Shift+S |
| Add Question | Ctrl+Shift+Q |

## Troubleshooting

### Can't Create Exam?
- ✅ Check user role is Trainer/Admin
- ✅ Check training session is selected
- ✅ Ensure at least 1 question added

### Options Format Error?
- ✅ Use valid JSON: `["A", "B", "C"]`
- ✅ Not `[A, B, C]` (without quotes)
- ✅ Not `["A", "B", "C",]` (no trailing comma)

### Timer Not Working?
- ✅ Refresh page
- ✅ Check browser console
- ✅ Try different browser

### Can't Assign Exam?
- ✅ Check students are enrolled
- ✅ Check same training session
- ✅ Select at least 1 student

## Before You Go Live

- [ ] Test exam as student
- [ ] Verify timer works
- [ ] Check PDF generation
- [ ] Verify email notifications (if enabled)
- [ ] Test on mobile device
- [ ] Backup database
- [ ] Document exam instructions
- [ ] Train instructors

## File Locations

| Item | Location |
|------|----------|
| Exams | `/exams/` |
| Create Exam | `/exams/create/` |
| Exam List | `/exams/` |
| Take Exam | `/exams/assignment/<id>/take/` |
| View Results | `/marking/results/` |

## Support

**Quick Links:**
- Full Guide: See `EXAM_SYSTEM_GUIDE.md`
- Technical Details: See `EXAM_SYSTEM_IMPLEMENTATION.md`
- Implementation Summary: See `IMPLEMENTATION_SUMMARY.md`

## Example Exam Timeline

### Week 1: Setup
- Create exam
- Add questions
- Test interface

### Week 2: Assignment
- Assign to students
- Set due dates
- Send notifications

### Week 3: Administration
- Monitor completion
- Review submissions
- Grade essays

### Week 4: Results
- Publish scores
- Generate reports
- Provide feedback

## Best Practices

### Exam Design
1. Mix question types
2. Start with easy questions
3. Progress to harder
4. Clear, specific wording
5. Single correct answer for MCQ

### Creating Questions
1. Read aloud to check clarity
2. Avoid double negatives
3. Keep options similar length
4. Randomize option positions
5. Include plausible distractors

### Student Experience
1. Clear instructions
2. Adequate time
3. Easy navigation
4. Clear question numbering
5. Submit confirmation

## FAQ

**Q: Can students retake exams?**
A: Not yet, but can be added. Contact admin.

**Q: Can I randomize questions?**
A: Not in v1. Planned for v2.

**Q: How do I grade essays?**
A: Manually in Results section.

**Q: Can I use images?**
A: Not yet. Planned for future.

**Q: Is offline mode available?**
A: Not yet. In roadmap.

**Q: How long are exams stored?**
A: Indefinitely. You can archive.

**Q: Can I export results?**
A: Yes, via Results section.

**Q: Are exams secure?**
A: Yes, with role-based access.

## Getting Help

1. **Check Documentation**: See guides above
2. **Review Examples**: In this file
3. **Contact Admin**: For technical issues
4. **Check Logs**: For system errors

## Next Steps

Now that you have a working exam system:

1. ✅ Create more exams
2. ✅ Assign to students
3. ✅ Monitor completion
4. ✅ Grade submissions
5. ✅ Provide feedback
6. ✅ Publish results

---

**Ready to create your first exam?**

**Start here:** Exams → Create Exam

---

**Last Updated**: January 2024  
**Version**: 1.0
