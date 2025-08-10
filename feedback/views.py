from django.shortcuts import render
from feedback.models import Feedback

def feedback_form(request):
    return render(request, 'feedback/feedback_form.html')

def thank_you(request):
    if request.method == 'POST':
        # Get the submitted form data
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Save it to the database
        Feedback.objects.create(
            name=name,
            email=email,
            message=message
        )

    return render(request, 'feedback/thank_you.html')
