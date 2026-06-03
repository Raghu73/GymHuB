from django.shortcuts import render,redirect,get_object_or_404
from exercise.models import Exercise,Musclegroup
from exercise.forms import Exerciseform 
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Create your views here.
@login_required
def exercise_list(request):
    exercise=Exercise.objects.filter(is_active=True).prefetch_related('primary_muscles')
    category=request.GET.get('category','')
    search=request.GET.get('search','')
    if category:
        exercise=exercise.filter(category=category)
    if search:
        exercise=exercise.filter(name__icontains=search)
    return render(request,'exercise/exercise_list.html',{
        'exercise':exercise,
        'categories':Exercise.CATEGORY_CHOICES,
        'selected_category':category,
        'search':search,
    })
@login_required
def exercise_edit(request,pk):
    if not request.user.is_staff:
        messages.error(request, "Only admin can edit exercises.")
        return redirect('exercise_list')

    exercise=get_object_or_404(Exercise,pk=pk)
    if request.method=='POST':
        form=Exerciseform(request.POST,instance=exercise)
        if form.is_valid():
            form.save()
            messages.success(request,'Exercise updated')
            return redirect('exercise_list')
    else:
        form=Exerciseform(instance=exercise)
    return render(request,'exercise/exercise_form.html',{'form':form,'action':'Edit','exercise':exercise})


@login_required
def exercise_delete(request,pk):
    if not request.user.is_staff:
        messages.error(request, "Only admin can delete  All  exercises ,Admin  not provide the control in hand of the User  .")
        return redirect('exercise_list')

    exercise=get_object_or_404(Exercise,pk=pk)
    if request.method =='POST':
        exercise.is_active=False
        exercise.save()
        messages.success(request,'Exercise Sucessfully Delated')
        return redirect('exercise_list')
    return render(request,'exercise/exercise_confirm_delete.html',{'exercise':exercise})

@login_required
def exercise_detail(request,pk):
    exercise=get_object_or_404(Exercise,pk=pk)
    return render(request,'exercise/exercise_details.html',{'exercise':exercise})

@login_required
def exercise_create(request):
    if not request.user.is_staff:
        messages.error(request, "Only admin can Add exercises.")
        return redirect('exercise_list')

    if request.method=='POST':
        form= Exerciseform(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,'Exercise Added Sucessfully')
            return redirect('exercise_list')
    else:
        form=Exerciseform()
    return render(request,'exercise/exercise_form.html',{
            'form':form,'action':"Add"
        })
        
        