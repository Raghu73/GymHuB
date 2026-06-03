from django.shortcuts import render,redirect,get_list_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth import login,logout
from django.db.models import Count
from members.forms import RegisterForm,ProfileForm
from .models import Memberprofile
from django.contrib import  messages
from exercise.models import Exercise
from sessionworkout.models import Workoutsession


# Create your views here.
def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method =='POST':
        form=RegisterForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('dashboard')
    else:
        form=RegisterForm()


    return render(request,'registration/register.html',{'form':form})
        

@login_required
def dashboard_view(request):
    profile=request.user.profile
    session=Workoutsession.objects.filter(member=request.user).order_by('-date')[:5]
    all_sessions=Workoutsession.objects.filter(member=request.user)


    stats={
        'total_sessions' : all_sessions.count(),
        'complete_sessions' : all_sessions.filter(status='completed').count(),
        'planned_sessions' : all_sessions.filter(status='planned').count(),
        'total_exercises' : Exercise.objects.filter(is_active=True).count(),
        'total_members' : Memberprofile.objects.count(),

        }
    return render(request,'members/dashboard.html',{
        'profile' : profile,
        'recent_session' : session,
        'stats':stats
    })




    # return render(request, 'members/dashboard.html', {'profile': profile})


@login_required
def profille_view(request):
    profile=request.user.profile
    if request.method=="POST":
        form=ProfileForm(request.POST,instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request,'Profile Edit Sucessfully')
            return redirect('profile')
    else:
        form=ProfileForm(instance=profile)
    return render(request,'members/profile.html',{'form':form, 'profile':profile})

@login_required
def member_list(request):
    members=Memberprofile.objects.select_related('user').all()
    return render(request,'members/members_list.html',{'members':members})


#landing page 

def landing_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render (request,'members/landing.html')

        
    