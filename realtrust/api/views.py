from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Project, Client, Contact, Subscriber

def landing_page(request):
    projects = Project.objects.all().order_by('-created_at')
    clients = Client.objects.all()

    if request.method == 'POST':
        if 'contact_form' in request.POST:
            Contact.objects.create(
                full_name=request.POST['full_name'],
                email=request.POST['email'],
                mobile=request.POST['mobile'],
                city=request.POST['city']
            )
            messages.success(request, 'Thank you! We will contact you soon.')

        elif 'newsletter' in request.POST:
            Subscriber.objects.get_or_create(email=request.POST['newsletter_email'])
            messages.success(request, 'Successfully subscribed to newsletter!')

        return redirect('home')

    return render(request, 'api/index.html', {
        'projects': projects,
        'clients': clients,
    })


def subscribe(request):
    if request.method == "POST":
        email = request.POST.get('email')
        Subscriber.objects.get_or_create(email=email)
        messages.success(request, "Subscribed successfully!")
    return redirect('/') 
