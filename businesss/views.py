from django.shortcuts import render,redirect
from django .http import HttpResponse
from django.contrib import messages
from django.contrib.auth import login, authenticate
from .forms import  *
from django.contrib.auth.forms import AuthenticationForm
from .models import *
from django.shortcuts import get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse
from django.contrib.auth.hashers import make_password
from django.contrib.auth.decorators import login_required
import csv
from django.http import HttpResponse
from .models import *



def export_view(request):
    response = HttpResponse(
        content_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="feedback.csv"'},
    )

    writer = csv.writer(response)

    writer.writerow(["Name", "Email", "Phone", "Form", "Questions", "Answers","Questions","Answers","Questions","Answers"])

    for fb in FeedbackResponse.objects.all():
        row = [fb.name, fb.email, fb.phone, fb.form.form_name]

        for ans in fb.answers.all():
            row.append(ans.question.question_text)
            row.append(ans.answer_text)

        writer.writerow(row)

    return response

def home(request):

    return render(request,"index.html")

def signup(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  
            return redirect('home')  
    else:
        form = RegisterForm()
    return render(request, 'signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user) 
            return redirect('home')
        else:
            return render(request, 'login.html', {'form': form})
    else:
        form = AuthenticationForm()
        return render(request, 'login.html', {'form': form})
    
def logout(request):

   return  render (request,'base.html')

@login_required
def newform(request):

    return render(request,'newform.html')

def setting(request):

    return render(request,'setting.html')


@login_required
def setup_feedback_view(request, pk=None):
    feedback_form = None
    if pk:
        feedback_form = get_object_or_404(FeedbackForm, pk=pk)

    if request.method == 'POST':
        form_name = request.POST.get('form_name')
        status = request.POST.get('status')
        business_id = request.POST.get('business')

        text_questions = request.POST.getlist('text_questions[]')
        rating_questions = request.POST.getlist('rating_questions[]')

        if feedback_form:
            # Update form details
            feedback_form.form_name = form_name
            feedback_form.status = status
            feedback_form.business_id = business_id
            feedback_form.save()

            # Delete old questions before creating new ones
            feedback_form.questions.all().delete()

            # Create new text questions
            for tq in text_questions:
                if tq.strip():
                    FeedbackQuestion.objects.create(
                        form=feedback_form,
                        question_text=tq.strip(),
                        question_type='text'
                    )
            # Create new rating questions
            for rq in rating_questions:
                if rq.strip():
                    FeedbackQuestion.objects.create(
                        form=feedback_form,
                        question_text=rq.strip(),
                        question_type='rating'
                    )
            messages.success(request, "Feedback form updated successfully.")
        else:
            # Create new form
            new_form = FeedbackForm.objects.create(
                form_name=form_name,
                status=status,
                business_id=business_id
            )

            # Create text questions
            for tq in text_questions:
                if tq.strip():
                    FeedbackQuestion.objects.create(
                        form=new_form,
                        question_text=tq.strip(),
                        question_type='text'
                    )
            # Create rating questions
            for rq in rating_questions:
                if rq.strip():
                    FeedbackQuestion.objects.create(
                        form=new_form,
                        question_text=rq.strip(),
                        question_type='rating'
                    )
            messages.success(request, "Feedback form created successfully.")

        return redirect('setup_form')

    context = {
        'edit_form': feedback_form,
        'form': feedback_form,
        'businesses': Business.objects.all(),
        'feedback_forms': FeedbackForm.objects.all(),
    }
    return render(request, 'setup_form.html', context)


@login_required
def member(request):
    print("in member view")

    if request.method == 'POST':
        print("POST method received")
 
        #Get form data
        email = request.POST.get("email")
        name = request.POST.get("first_name")
        lname = request.POST.get("last_name")

        print(email, name, lname,"received data")

     
        add_member = TeamMember.objects.create(
            email=email,
            name=name,
            lname=lname,
        )
        print(add_member, " member object created and saved")

    
        activation_link = request.build_absolute_uri(
            reverse('login_conform', kwargs={'member_id': add_member.id})
        )

        
        subject = "Set your password"
        message = (
            f"Welcome to our business group, {name}!\n\n"
            f"You have been added as a team member.\n"
            f"To activate your account, please create your password by clicking the link below:\n\n"
            f"{activation_link}\n\n"
 
        )

        try:
            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [email],
                fail_silently=False
            )
            print("Email sent successfully.")
        except Exception as e:
            print("Email not sent:", e)

        return redirect('member')

    teams = TeamMember.objects.all()
    return render(request, "team.html", {'teams': teams})


@login_required
def update_member(request,pk):
    print(",,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,,")
    item = get_object_or_404(TeamMember, pk=pk)
    print(item,'itemmmmmmmmmmmmm')

    if request.method == 'POST':
        item.email = request.POST.get('email')
        item.name = request.POST.get('name')
        item.lname = request.POST.get('lname')


        item.save()
        return redirect('member')
    context = {
        'items': item
    }
    return render(request, 'team.html', context)
    

@login_required
def remove_member(request,pk):
  print("rrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr")
  Team = get_object_or_404(TeamMember, pk=pk)
  Team.delete()
  return redirect('member')


def feedback(request):

    return render(request,'feedback.html')


@login_required
def send_mail_page(request):
    context = {}

    if request.method == 'POST':
        address = request.POST.get('address')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        if address and subject and message:
            try:
                send_mail(subject, message, settings.EMAIL_HOST_USER, [address])
                context['result'] = 'Email sent successfully'
            except Exception as e:
                context['result'] = f'Error sending email: {e}'
        else:
            context['result'] = 'All fields are required'
    
    return render(request, "index.html", context)
  
@login_required
def delete_feedback_form(request, pk):
    form = get_object_or_404(FeedbackForm, pk=pk)
    form.delete()
    return redirect('setup_form')


def login_conform(request, member_id):
    member = get_object_or_404(TeamMember, id=member_id)

    if request.method == 'POST':
        email = request.POST.get("email")
        name = request.POST.get("name")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if not all([email, name, password, confirm_password]):
            messages.error(request, "All fields are required.")
            return render(request, 'set_password.html', {'member': member})

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return render(request, 'set_password.html', {'member': member})

        # Update member fields
        member.email = email
        member.name = name
        member.password = make_password(password)
        member.status = 'active'
        member.save()

        messages.success(request, "Account activated successfully. Please log in.")
        return redirect('login') 

    return render(request, 'set_password.html', {'member': member})

@login_required
def form_view(request, form_id):
    form = get_object_or_404(FeedbackForm, pk=form_id, status='active')
    questions = form.questions.all()

    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')

        if not name or not email:
            # Return the form with error message if name or email missing
            return render(request, 'form.html', {
                'form': form,
                'questions': questions,
                'error': "Name and Email are required."
            })

        response = FeedbackResponse.objects.create(
            form=form,
            name=name,
            email=email,
            phone=phone
        )

        for question in questions:
            answer_text = request.POST.get(f'question_{question.id}')
            if answer_text:
                Answer.objects.create(
                    response=response,
                    question=question,
                    answer_text=answer_text
                )

        return render(request, 'feedback.html', {
            'form': form,
            'questions': questions,
            'submitted': True,
            'submitted_answers': response.answers.all(),
            'response': response,
        })

    return render(request, 'form.html', {
        'form': form,
        'questions': questions
    })

def thank_you(request):
    responses = FeedbackResponse.objects.prefetch_related('answers', 'form').order_by('-submitted_at')

    total_rating = 0
    count_rating = 0

    for response in responses:
        for answer in response.answers.all():
            if answer.question.question_type == 'rating':
                try:
                    val = float(answer.answer_text)
                    total_rating += val
                    count_rating += 1
                except:
                    pass

    overall_avg = round(total_rating / count_rating, 2) if count_rating > 0 else 0

    context = {
        'responses': responses,
        'overall_avg': overall_avg,
    }
    return render(request, 'feedback.html', context)

@login_required
def UserProfile(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')

       
        user = request.user
        user.username = username
        user.email = email
        user.save()

        return redirect('home')  

    user_data = {
        'username': request.user.username,
        'email': request.user.email,
    }

    return render(request, 'userprofile.html', {'user_data': user_data})



def update_feedback_form(request, pk):
    feedback_form = get_object_or_404(FeedbackForm, pk=pk)

    if request.method == 'POST':
        form_name = request.POST.get('form_name', '').strip()
        status = request.POST.get('status', '').strip()
        business_id = request.POST.get('business')
        print(request.POST)
        if not status:
            messages.error(request, "Status is required.")
            return redirect('setup_form')

       
        feedback_form.form_name = form_name
        feedback_form.status = status  
        feedback_form.business_id = business_id
        feedback_form.save()

        feedback_form.questions.all().delete()

        text_questions = request.POST.getlist('text_questions[]')
        for question in text_questions:
            if question.strip():
                FeedbackQuestion.objects.create(
                    form=feedback_form,
                    question_text=question.strip(),
                    question_type='text'
                )

        rating_questions = request.POST.getlist('rating_questions[]')
        for question in rating_questions:
            if question.strip():
                FeedbackQuestion.objects.create(
                    form=feedback_form,
                    question_text=question.strip(),
                    question_type='rating'
                )

        messages.success(request, "Feedback form updated successfully.")
        return redirect('setup_form')