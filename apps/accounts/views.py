from django.http import HttpResponse


def home(request):

    return HttpResponse(

        "<h2>Employee HR Management System</h2>"

    )