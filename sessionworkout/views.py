from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from sessionworkout.models import Workoutsession,Exerciselog,Setlog
from sessionworkout.forms import Workoutsessionform,Exerciselogform,Setlogform
# Create your views here.
@login_required
def session_list(request):
    sessions=Workoutsession.objects.filter(member=request.user).prefetch_related('exercise_logs')
    status = request.GET.get('status','')
    if status:
        sessions=sessions.filter(status=status)
    return render(request,'sessionworkout/session_list.html',{
        'sessions':sessions,
        'status_choices':Workoutsession.status_choices,
        'selected_status':status,
    })


@login_required
def session_detail(request,pk):
    session = get_object_or_404(Workoutsession,pk=pk,member=request.user)
    return render(request,'sessionworkout/session_detail.html',{'session':session})


@login_required
def session_create(request):
    if request.method=='POST':
        form = Workoutsessionform(request.POST)
        if form.is_valid():
            session = form.save(commit=False)
            session.member=request.user
            session.save()
            messages.success(request,'workout session created')
            return redirect('session_detail',pk=session.pk)
    else:
        form=Workoutsessionform()
    return render(request,'sessionworkout/session_form.html',{'form':form,'action':'Create'})


@login_required
def session_edit(request,pk):
    session=get_object_or_404(Workoutsession,pk=pk ,member=request.user)
    if request.method=='POST':
        form=Workoutsessionform(request.POST,instance=session)
        if form.is_valid():
            form.save()
            messages.success(request,'session updated')
            return redirect('session_detail',pk=session.pk)
        
    else:
        form=Workoutsessionform(instance=session)
    return render (request,'sessionworkout/session_form.html',{'form':form,'action':'Edit','session':session})
    
@login_required
def session_delete(request,pk):
    session=get_object_or_404(Workoutsession,pk=pk,member=request.user)
    if request.method=='POST':
        session.delete()
        messages.success(request,'Session Deleted')
        return redirect('session_list')
    return render(request,'sessionworkout/session_confirm_delete.html',{'session':session})

@login_required
def add_exercise_log(request,session_pk):
    session=get_object_or_404(Workoutsession,pk=session_pk,member=request.user)
    if request.method =='POST':
        form= Exerciselogform(request.POST)
        if form.is_valid():
            log = form.save(commit=False)
            log.session=session
            log.save()
            messages.success(request,'Exercise add to session !')
            return redirect('session_detail',pk=session_pk)
    else:
        form=Exerciselogform()
    return render(request,'sessionworkout/exercise_log_form.html',{'form':form,'session':session})
    
@login_required
def add_set_log(request,log_pk):
    log=get_object_or_404(Exerciselog,pk=log_pk,session__member=request.user)
    if request.method =='POST':
        form=Setlogform(request.POST)
        if form.is_valid():
            s =form.save(commit=False)
            s.exercise_log=log
            s.save()
            return redirect('session_detail',pk=log.session_id)

    else:
        next_num=log.set_logs.count()+1 
        form=Setlogform(initial={'set_number':next_num})
    return render(request,'sessionworkout/set_log_form.html',{'form':form,'log':log})






