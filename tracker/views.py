from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import HttpResponse
from django.contrib import messages

from .models import Profile, StudyRecord  # Your models
from .forms import StudyRecordForm

# --------------------------
# USER REGISTRATION
# --------------------------
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib import messages
from django.shortcuts import render, redirect
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.template.loader import render_to_string
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from .models import Profile
from django.conf import settings

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib import messages
from .models import Profile
from django.contrib.auth.decorators import login_required


def register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return render(request, 'tracker/register.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already used")
            return render(request, 'tracker/register.html')

        user = User.objects.create_user(username=username, email=email, password=password)

        # ✅ Only create Profile if not exists
        if not hasattr(user, 'profile'):
            Profile.objects.create(user=user)

        login(request, user)
        return redirect('welcome')

    return render(request, 'tracker/register.html')


from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Profile, StudyRecord  # or Score if you use that
from django.contrib.auth.models import User

@login_required
def welcome_page(request):
    # Get the user's profile
    profile = Profile.objects.get(user=request.user)

    # Calculate average percentage
    user_scores = StudyRecord.objects.filter(user=request.user)  # or Score.objects.filter(user=request.user)
    if user_scores.exists():
        average_percentage = round(sum(s.percentage for s in user_scores) / user_scores.count(), 2)
    else:
        average_percentage = 0

    context = {
        'profile': profile,
        'average_percentage': average_percentage,
        'user': request.user
    }
    return render(request, 'tracker/welcome.html', context)




def verify_account(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)
    except (User.DoesNotExist, ValueError, TypeError):
        user = None

    if user and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        messages.success(request, "Email verified! You can now log in.")
        return redirect('login')
    else:
        messages.error(request, "Invalid or expired verification link.")
        return redirect('register')



# --------------------------
# USER LOGIN
# --------------------------
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('welcome')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'tracker/login.html')


# --------------------------
# USER LOGOUT
# --------------------------
@login_required
def user_logout(request):
    logout(request)
    return redirect('login')


# --------------------------
# WELCOME PAGE
# --------------------------

# --------------------------
# PROFILE PICTURE HANDLERS
# --------------------------
@login_required
def update_profile_picture(request):
    if request.method == 'POST' and request.FILES.get('profile_picture'):
        profile = request.user.profile
        profile.profile_picture = request.FILES['profile_picture']
        profile.save()
    return redirect('welcome')


@login_required
def remove_profile_picture(request):
    profile = request.user.profile
    if profile.profile_picture:
        profile.profile_picture.delete(save=True)
    return redirect('welcome')


# --------------------------
# STUDY RECORDS
# --------------------------
@login_required
def add_record(request):
    if request.method == 'POST':
        form = StudyRecordForm(request.POST)
        if form.is_valid():
            record = form.save(commit=False)
            record.user = request.user
            # Calculate percentage
            record.percentage = round((record.score / record.total_questions) * 100, 2)
            record.save()
            return redirect('welcome')
    else:
        form = StudyRecordForm()
    return render(request, 'tracker/add_record.html', {'form': form})


@login_required
def view_records(request):
    records = StudyRecord.objects.filter(user=request.user).order_by('subject', 'year')
    return render(request, 'tracker/view_records.html', {'records': records})


@login_required
def edit_record(request, record_id):
    record = get_object_or_404(StudyRecord, id=record_id, user=request.user)
    if request.method == 'POST':
        form = StudyRecordForm(request.POST, instance=record)
        if form.is_valid():
            record = form.save(commit=False)
            record.percentage = round((record.score / record.total_questions) * 100, 2)
            record.save()
            return redirect('view_records')
    else:
        form = StudyRecordForm(instance=record)

    return render(request, 'tracker/add_record.html', {'form': form, 'record': record})


@login_required
def delete_record(request, record_id):
    record = get_object_or_404(StudyRecord, id=record_id, user=request.user)
    if request.method == 'POST':
        record.delete()
        return redirect('view_records')
    return render(request, 'tracker/confirm_delete.html', {'record': record})
