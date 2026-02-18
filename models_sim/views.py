
from django.shortcuts import render, redirect
from .forms import StudentForm
from .models import Student

#insert student data into database
def student_form(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()   # Saves data directly to DB
            return redirect('student_list')
        
    else:
        form = StudentForm()
    return render(request, 'student_form.html', {'form': form})



#display student data from database
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students':  students})

#update student data
def update_student(request, id):
    student = Student.objects.get(id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('student_list')
    return render(request, 'student_form.html', {'form': form})

#delete student data
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('student_list')

# | Feature       | Normal Form                       | Model Form                               |
# | ------------- | --------------------------------- | ---------------------------------------- |
# | Definition    | Built manually using `forms.Form` | Based on a model using `forms.ModelForm` |
# | Data Binding  | Manual                            | Automatic (model linked)                 |
# | Database Save | You write `obj.save()` manually   | Has built-in `.save()` method            |
# | Maintenance   | Tedious if model changes          | Automatically syncs with model           |
# | Use Case      | Simple input (no DB link)         | When working with model data (CRUD)      |
#is easy to use and maintain for database-related forms.


#this  is updated table for CRUD operations using Model Forms
# | Task   | What Happens           | Method                       |
# | ------ | ---------------------- | ---------------------------- |
# | Create | Add new record         | `form.save()`                |
# | Read   | Retrieve data          | `Model.objects.all()`        |
# | Update | Modify existing record | `form.save(instance=object)` |
# | Delete | Remove record          | `object.delete()`            |
