
from django.shortcuts import render
from .models import Owner, Pet, Vaccination
from django.utils import timezone


def dashboard(request):
    total_owners = Owner.objects.count()
    total_pets = Pet.objects.count()
    total_vaccinations = Vaccination.objects.count()

    upcoming_vaccinations = Vaccination.objects.filter(
        next_due_date__gte=timezone.now().date()
    ).order_by('next_due_date')[:5]
    overdue_vaccinations = Vaccination.objects.filter(
    next_due_date__lt=timezone.now().date()
).order_by('next_due_date')


    context = {
        'total_owners': total_owners,
        'total_pets': total_pets,
        'total_vaccinations': total_vaccinations,
        'upcoming_vaccinations': upcoming_vaccinations,
        'overdue_vaccinations': overdue_vaccinations,
    }

    return render(request, 'clinic/dashboard.html', context)


def pet_list(request):
    search_query = request.GET.get('q', '')

    pets = Pet.objects.select_related('owner').all().order_by('pet_name')

    if search_query:
        pets = pets.filter(
            pet_name__icontains=search_query
        ) | pets.filter(
            owner__name__icontains=search_query
        ) | pets.filter(
            species__icontains=search_query
        )

    context = {
        'pets': pets,
        'search_query': search_query,
    }

    return render(request, 'clinic/pet_list.html', context)
