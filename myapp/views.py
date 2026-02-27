from django.shortcuts import render, redirect, get_object_or_404
from . forms import StudentForm
from .models import Student


# Create your views here.
def index(request):
    return render(request, 'users/index.html')
def student(request):
    form = StudentForm(request.POST or None)

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('index')
    return render(request, 'admin/students.html', {'form': form})

#r-read data from database
def dashboard(request):
    records = Student.objects.all()
    return render(request, 'admin/admin_dashboard.html', {'records': records})

#update records
def update_student(request,id):
    student=get_object_or_404(Student, pk=id)
    form=StudentForm(request.POST or None,instance=student)
    if request.method == 'POST':
        form.save()
        return redirect('dashboard')
    return render(request, 'admin/students.html', {'form':form})