from django.shortcuts import render, HttpResponse, HttpResponseRedirect
from .models import Person
from django.db.models import Avg, Min, Max, Sum

def ind(request):
    # create=Person.objects.create(name='Boris', age=17)
    # delete=Person.objects.filter(id=7)
    # delete.delete()
    latest=Person.objects.latest('name')
    earliest=Person.objects.earliest('id')
    first=Person.objects.first()
    last=Person.objects.last()
    exists=Person.objects.filter(name='Sasha').exists()
    contains=Person.objects.filter(age__lt=30).contains(first)
    print(f'Объект с самыми последними изменениями: {latest.name}, Объект с самыми ранними изменениями: {earliest.name}, Первый объект: {first.name}, Последний объект: {last.name}, Есть ли Саша в списке: {exists}, Меньше ли Артёму 30 лет: {contains}')
    number=Person.objects.count()
    print(number)
    avg_age=Person.objects.aggregate(Avg("age"))
    print(avg_age.values())
    min_age=Person.objects.aggregate(Min("age"))
    print(min_age)
    max_age=Person.objects.aggregate(Max("age"))
    print(max_age)
    people = Person.objects.raw("SELECT id, name FROM djangoapp_person")
    for person in people:
        print(person.name)
    return HttpResponse()

def index(request):
    people = Person.objects.all()
    return render(request, "index.html", {"people": people}) 

def create(request):
    if request.method == "POST":
        person=Person()
        person.name=request.POST.get("name")
        person.age=request.POST.get("age")
        person.save()
    return HttpResponseRedirect("/")

def edit(request, id):
        person = Person.objects.get(id=id)
        if request.method == "POST":
            person.name = request.POST.get("name")
            person.age = request.POST.get("age")
            person.save()
            return HttpResponseRedirect("/")
        else:
            return render(request, "edit.html", {"person": person})
        
def delete(request, id):
        person = Person.objects.get(id=id)
        person.delete()
        return HttpResponseRedirect("/")


