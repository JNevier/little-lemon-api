from datetime import date

from django.shortcuts import render


def home(request):
    # The context is a dictionary of values the template can use.
    context = {'current_year': date.today().year}
    return render(request, 'index.html', context)
