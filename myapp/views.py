from django.shortcuts import render
from .models import Person
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
# Create your views here.
def main(request):
    if request.POST:
        model = Person()
        model.first_name = request.POST.get('first_name','')
        model.last_name = request.POST.get('last_name','')
        model.company = request.POST.get('company', '')
        model.email = request.POST.get('email', '')
        model.phone = request.POST.get('area_code', '') + request.POST.get('phone', '')
        model.course_type = request.POST.get('course_type', '')
        model.subject = request.POST.get('subject', '')
        model.exist = request.POST.get('exist', '')
        model.save()
        print(request.POST)
    return render(request,'index.html')

def person_list(request):
    persons = Person.objects.all()

    page = request.GET.get('page', 1)
    paginator = Paginator(persons, 10)  # har sahifada 10 ta odam

    try:
        persons_page = paginator.page(page)
    except PageNotAnInteger:
        persons_page = paginator.page(1)
    except EmptyPage:
        persons_page = paginator.page(paginator.num_pages)

    return render(request, 'person_list.html', {
        'persons': persons_page
    })


# def register(request):
#     if request.POST:

#         print(request.POST)
#     return render(request,'register.html')