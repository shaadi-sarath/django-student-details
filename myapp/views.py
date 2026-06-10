from django.shortcuts import render,redirect
from . models import Student

def home(request):
    user=Student.objects.all()
    if request.method == 'POST':
        a=request.POST.get('username')  
        b=request.POST.get('user-age')
        Student.objects.create(name=a,age=b)
        return redirect(home)
    return render(request,'index.html',{"user":user})

def delete_student(request,id):
    a=Student.objects.filter(id=id)
    a.delete()
    return redirect(home)
def update_student(request,id):
    a=Student.objects.get(id=id)
    if request.method == 'POST':
        a.name=request.POST.get('username')  
        a.age=request.POST.get('user-age')
        a.save()
        return redirect(home)
    return render(request,'update.html',{'a':a})