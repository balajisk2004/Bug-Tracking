from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import AuthenticationForm
from django.db.models import Count, Q
from django.core.paginator import Paginator
from .models import Bug, Comment
from .forms import UserRegisterForm, BugForm, BugUpdateForm, CommentForm
import json

def home(request):
    # Home page with login/register options
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')

def register(request):
    # User registration
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Account created successfully! Welcome {user.username}!')
            return redirect('dashboard')
        else:
            for error in form.errors.values():
                messages.error(request, error)
    else:
        form = UserRegisterForm()
    
    return render(request, 'registration/register.html', {'form': form})

def user_login(request):
    # User login
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back {username}!')
                return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = AuthenticationForm()
    
    return render(request, 'registration/login.html', {'form': form})

def user_logout(request):
    """User logout"""
    logout(request)
    messages.success(request, 'You have been successfully logged out.')
    return redirect('home')

@login_required
def dashboard(request):
    # Dashboard with clickable statistics
    total_bugs = Bug.objects.count()
    open_bugs = Bug.objects.filter(status='OPEN').count()
    in_progress_bugs = Bug.objects.filter(status='IN_PROGRESS').count()
    resolved_bugs = Bug.objects.filter(status='RESOLVED').count()
    closed_bugs = Bug.objects.filter(status='CLOSED').count()
    
    my_assigned_bugs = Bug.objects.filter(assigned_to=request.user).count()
    my_created_bugs = Bug.objects.filter(created_by=request.user).count()
    recent_bugs = Bug.objects.all().order_by('-created_at')[:5]
    
    # Get status and priority distribution
    from django.db.models import Count
    status_stats = list(Bug.objects.values('status').annotate(count=Count('status')))
    priority_stats = list(Bug.objects.values('priority').annotate(count=Count('priority')))
    
    context = {
        'total_bugs': total_bugs,
        'open_bugs': open_bugs,
        'in_progress_bugs': in_progress_bugs,
        'resolved_bugs': resolved_bugs,
        'closed_bugs': closed_bugs,
        'my_assigned_bugs': my_assigned_bugs,
        'my_created_bugs': my_created_bugs,
        'recent_bugs': recent_bugs,
        'status_stats': status_stats,  
        'priority_stats': priority_stats, 
    }
    return render(request, 'dashboard.html', context)


@login_required
def bug_list(request):
    # List all bugs with search and filter
    bugs = Bug.objects.all().order_by('-created_at')
    
    search_query = request.GET.get('search', '')
    status_filter = request.GET.get('status', '')
    priority_filter = request.GET.get('priority', '')
    assigned_filter = request.GET.get('assigned', '')
    
    if search_query:
        bugs = bugs.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(created_by__username__icontains=search_query)
        )
    
    if status_filter:
        bugs = bugs.filter(status=status_filter)
    
    if priority_filter:
        bugs = bugs.filter(priority=priority_filter)
    
    if assigned_filter == 'me':
        bugs = bugs.filter(assigned_to=request.user)
    elif assigned_filter == 'unassigned':
        bugs = bugs.filter(assigned_to__isnull=True)
    
    paginator = Paginator(bugs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'status_filter': status_filter,
        'priority_filter': priority_filter,
        'assigned_filter': assigned_filter,
    }
    return render(request, 'bugs/bug_list.html', context)

@login_required
def bug_create(request):
    # Create new bug
    if request.method == 'POST':
        form = BugForm(request.POST)
        if form.is_valid():
            bug = form.save(commit=False)
            bug.created_by = request.user
            bug.save()
            messages.success(request, f'Bug "{bug.title}" created successfully!')
            return redirect('bug_detail', bug.id)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BugForm()
    
    return render(request, 'bugs/bug_form.html', {'form': form, 'title': 'Create Bug'})

@login_required
def bug_detail(request, pk):
    # View bug details
    bug = get_object_or_404(Bug, pk=pk)
    comments = bug.comments.all().order_by('-created_at')
    
    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.bug = bug
            comment.user = request.user
            comment.save()
            messages.success(request, 'Comment added successfully!')
            return redirect('bug_detail', pk=bug.id)
    else:
        comment_form = CommentForm()
    
    context = {
        'bug': bug,
        'comments': comments,
        'comment_form': comment_form,
    }
    return render(request, 'bugs/bug_detail.html', context)

@login_required
def bug_update(request, pk):
    # Update bug
    bug = get_object_or_404(Bug, pk=pk)
    
    if bug.created_by != request.user and not request.user.is_superuser:
        messages.error(request, 'You do not have permission to edit this bug.')
        return redirect('bug_detail', pk=bug.id)
    
    if request.method == 'POST':
        form = BugUpdateForm(request.POST, instance=bug)
        if form.is_valid():
            bug = form.save()
            messages.success(request, f'Bug "{bug.title}" updated successfully!')
            return redirect('bug_detail', bug.id)
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = BugUpdateForm(instance=bug)
    
    return render(request, 'bugs/bug_form.html', {'form': form, 'title': 'Update Bug'})

@login_required
def bug_delete(request, pk):
    # Delete bug - COMPLETELY 
    bug = get_object_or_404(Bug, pk=pk)
    
    # Check permission
    if bug.created_by != request.user and not request.user.is_superuser:
        messages.error(request, 'You do not have permission to delete this bug.')
        return redirect('bug_detail', pk=bug.id)
    
    if request.method == 'POST':
        try:
            bug_title = bug.title
            bug.delete()
            messages.success(request, f'Bug "{bug_title}" has been successfully deleted!')
            return redirect('bug_list')
        except Exception as e:
            messages.error(request, f'Error deleting bug: {str(e)}')
            return redirect('bug_detail', pk=bug.id)
    
    return render(request, 'bugs/bug_confirm_delete.html', {'bug': bug})

@login_required
def update_bug_status(request, pk, status):
    # Update bug status
    bug = get_object_or_404(Bug, pk=pk)
    
    valid_statuses = ['OPEN', 'IN_PROGRESS', 'RESOLVED', 'CLOSED']
    if status in valid_statuses:
        bug.status = status
        bug.save()
        messages.success(request, f'Bug status updated to {bug.get_status_display()}')
    else:
        messages.error(request, 'Invalid status')
    
    return redirect('bug_detail', pk=bug.id)

@login_required
def filter_bugs_by_status(request, status):
    # Filter bugs by status for dashboard click
    if status == 'all':
        bugs = Bug.objects.all()
    elif status == 'open':
        bugs = Bug.objects.filter(status='OPEN')
    elif status == 'in_progress':
        bugs = Bug.objects.filter(status='IN_PROGRESS')
    elif status == 'resolved':
        bugs = Bug.objects.filter(status='RESOLVED')
    elif status == 'closed':
        bugs = Bug.objects.filter(status='CLOSED')
    else:
        bugs = Bug.objects.all()
    
    search_query = request.GET.get('search', '')
    if search_query:
        bugs = bugs.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query)
        )
    
    paginator = Paginator(bugs, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'filter_type': status,
    }
    return render(request, 'bugs/filtered_bugs.html', context)