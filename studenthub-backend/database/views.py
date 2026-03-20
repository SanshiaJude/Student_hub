from django.http import JsonResponse
from django.contrib.auth import authenticate

from .models import Subject, Resource


from django.contrib.auth.models import User
import json
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def signup(request):

    if request.method == "POST":

        data = json.loads(request.body)

        username = data["username"]
        password = data["password"]

        User.objects.create_user(
            username=username,
            password=password
        )

        return JsonResponse({"message":"user created"})


@csrf_exempt
def login_view(request):

    data = json.loads(request.body)

    username = data.get("username")
    password = data.get("password")

    user = authenticate(username=username,password=password)

    if user:

        if user.is_staff:
            return JsonResponse({"role":"admin"})

        return JsonResponse({"role":"student"})

    return JsonResponse({"error":"invalid login"})


def subjects(request):

    data = list(Subject.objects.values())

    return JsonResponse(data,safe=False)


@csrf_exempt
def add_subject(request):

    data = json.loads(request.body)

    Subject.objects.create(
        name=data["name"],
        semester=data["semester"]
    )

    return JsonResponse({"message":"subject added"})


@csrf_exempt
def delete_subject(request,pk):

    Subject.objects.get(id=pk).delete()

    return JsonResponse({"message":"deleted"})


def subject_resources(request,pk):

    resources = list(Resource.objects.filter(subject_id=pk).values())

    return JsonResponse(resources,safe=False)


@csrf_exempt
def add_resource(request):

    title = request.POST.get("title")
    subject_id = request.POST.get("subject")

    file = request.FILES.get("file")
    link = request.POST.get("link")

    subject = Subject.objects.get(id=subject_id)

    Resource.objects.create(
        title=title,
        subject=subject,
        file=file,
        link=link
    )

    return JsonResponse({"message":"resource added"})

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from .models import Resource

@csrf_exempt
def delete_resource(request, id):

    if request.method == "POST":
        resource = Resource.objects.get(id=id)
        resource.delete()

        return JsonResponse({"message":"resource deleted"})