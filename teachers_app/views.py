from django.shortcuts import render, redirect

# Create your views here.

teachers_list = [
    {'id': 1, 'f_name': 'أحمد', 'l_name': 'محمد', 'subject': 'الرياضيات', 'status': True},
    {'id': 2, 'f_name': 'فاطمة', 'l_name': 'علي', 'subject': 'اللغة العربية', 'status': True},
    {'id': 3, 'f_name': 'يوسف', 'l_name': 'خالد', 'subject': 'الفيزياء', 'status': False},
]


def teacher_list(request):
    return render(request, 'teachers_app/teacher_list.html', {'teachers': teachers_list})


def teacher_add(request):
    if request.method == 'POST':
       
        new_teacher = {
            'id': len(teachers_list) + 1,  # توليد معرف جديد
            'f_name': request.POST.get('f_name'),
            'l_name': request.POST.get('l_name'),
            'subject': request.POST.get('subject'),
            'status': request.POST.get('status') == 'on',
        }
        teachers_list.append(new_teacher)
        return redirect('teacher_list')
    return render(request, 'teachers_app/teacher_form.html', {'page_title': 'إضافة معلم جديد'})


def teacher_edit(request, teacher_id):
    teacher = next((t for t in teachers_list if t['id'] == teacher_id), None)
    if request.method == 'POST':
        teacher['f_name'] = request.POST.get('f_name')
        teacher['l_name'] = request.POST.get('l_name')
        teacher['subject'] = request.POST.get('subject')
        teacher['status'] = request.POST.get('status') == 'on'
        return redirect('teacher_list')
    return render(request, 'teachers_app/teacher_form.html', {'page_title': 'تعديل بيانات المعلم', 'teacher': teacher})


def teacher_delete(request, teacher_id):
    teacher = next((t for t in teachers_list if t['id'] == teacher_id), None)
    if request.method == 'POST':
        teachers_list.remove(teacher)
        return redirect('teacher_list')
    return render(request, 'teachers_app/teacher_confirm_delete.html', {'teacher': teacher})