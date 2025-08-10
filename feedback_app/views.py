from django.shortcuts import render
from feedback_app.models import Feedback  # Make sure the model import is correct

def home(request):
    return render(request, 'home.html')  # This renders the home page

def feedback_form(request):
    return render(request, 'feedback/feedback_form.html')  # Shows the feedback form

def thank_you(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        # Save feedback to the database
        Feedback.objects.create(
            name=name,
            email=email,
            message=message
        )

    return render(request, 'feedback/thank_you.html')  # Thank-you page after submission
