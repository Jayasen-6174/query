from django.shortcuts import render
from app.models import *
# Create your views here.
def home(request):
    # students = Student.objects.all() #return  the all data
    # print(students)


    # filter = Student.objects.filter(city='indore')
    # print("filter = ",filter)

    # exclude = Student.objects.exclude(city='sagar')
    # print("exclude = ",exclude)

    # sorting = Student.objects.order_by('name')
    # print("sorting = ",sorting)

    # dict = Student.objects.values()
    # print("dict = ",dict)

    # dict = Student.objects.values('name','city')
    # print("dict = ",dict)

    # tuple = Student.objects.values_list()
    # print("tuple = ",tuple)

    # tuple = Student.objects.values_list("name","age")
    # print("tuple = ",tuple)

    student = Student.objects.get(id=2)  
    print("student = ",student)

    student = Student.objects.first()
    print("student = ",student)

    student = Student.objects.last()
    print("student = ",student)

    student = Student.objects.latest('id')
    print("student = ",student)

    check = Student.objects.filter(name='rahul').exists()
    print(check)

    check = Student.objects.filter(name='aashi').exists()
    print(check)

    Student.objects.create(
        name='aashi',
        age=21,
        city='Mumbai',
    )

    update = Student.objects.filter(id=1).update(age=80)
    print(update)

    delete = Student.objects.filter(id=1).delete()
    print(delete)

    total = Student.objects.count()
    print(total)

    student, created = Student.objects.get_or_create(
        name = 'Mehak',
        defaults={
            'age' : 22,
            'city' : 'bhopal',
        }
    )
    print("students = ",student)
    print("created = ",created)

    students = [
        Student(
            name = 'A',
            age = 20,
            city = 'Delhi'
        ),
        Student(
            name = 'B',
            age = 23,
            city = "Indore"
        ),
        Student(
            name = 'C',
            age = 22,
            city = "Bhopal"
        )
    ]
    print("students = ",students)

    return render(request,'home.html')