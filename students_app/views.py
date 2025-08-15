from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.



from .models import Students
from .forms import StudentForm

def home(request):
    return render(request, 'home.html')
# دالة عرض قائمة الطلاب
def student_list(request):
    students = Students.objects.all()
    return render(request, 'students_app/student_list.html', {'students': students})

# دالة إضافة طالب جديد
def student_add(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'students_app/student_form.html', {'form': form, 'page_title': 'إضافة طالب جديد'})

# دالة تعديل بيانات طالب
def student_edit(request, pk):
    student = get_object_or_404(Students, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'students_app/student_form.html', {'form': form, 'page_title': 'تعديل بيانات الطالب'})

# دالة حذف طالب
def student_delete(request, pk):
    student = get_object_or_404(Students, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'students_app/student_confirm_delete.html', {'student': student})