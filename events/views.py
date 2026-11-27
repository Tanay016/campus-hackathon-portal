from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from .models import Event, Team, Registration


def dashboard(request):
    events = Event.objects.all().order_by('event_date')
    return render(request, 'events/index.html', {'events': events})


def signup_view(request):
    if request.user.is_authenticated:
        return redirect('events:dashboard')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('events:dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('events:dashboard')
    error = None
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('events:dashboard')
        error = 'Invalid username or password.'
    return render(request, 'registration/login.html', {'error': error})


def logout_view(request):
    logout(request)
    return redirect('events:dashboard')


def search_events(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', 'ALL')

    events = Event.objects.all().order_by('event_date')
    if category != 'ALL':
        events = events.filter(category=category)
    if query:
        events = events.filter(Q(title__icontains=query) | Q(description__icontains=query))

    data = [
        {
            'id': e.id,
            'title': e.title,
            'category': e.get_category_display(),
            'description': e.description[:140],
            'venue': e.venue,
            'event_date': e.event_date.strftime('%b %d, %Y · %H:%M'),
            'max_team_size': e.max_team_size,
        }
        for e in events
    ]
    return JsonResponse({'events': data})


@login_required
def register_event(request, event_id):
    if request.method != 'POST':
        return JsonResponse({'success': False, 'message': 'POST required.'}, status=405)

    team_name = request.POST.get('team_name', '').strip()
    if len(team_name) < 3:
        return JsonResponse({'success': False, 'message': 'Team name must be at least 3 characters.'}, status=400)

    event = get_object_or_404(Event, id=event_id)
    if Team.objects.filter(event=event, leader=request.user).exists():
        return JsonResponse({'success': False, 'message': 'You already registered a team for this event.'}, status=400)

    team = Team.objects.create(team_name=team_name, leader=request.user, event=event)
    team.members.add(request.user)
    Registration.objects.create(team=team, event=event)

    return JsonResponse({
        'success': True,
        'message': f'Registered "{team.team_name}"! Invite Code: {team.invite_code}'
    })


def event_leaderboard(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    regs = Registration.objects.filter(event=event).select_related('team').order_by('-score', 'registered_at')
    data = [
        {
            'team_name': r.team.team_name,
            'invite_code': r.team.invite_code,
            'score': r.score,
        }
        for r in regs
    ]
    return JsonResponse({'event': event.title, 'leaderboard': data})