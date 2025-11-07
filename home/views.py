from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import*
from .forms import prdct_form,announ_form,Student_form,Complaint_form
from django.utils.crypto import get_random_string
from django.core.mail import send_mail
from django.contrib.auth.models import User
from django.conf import settings


# Create your views here.

def index(request):
    return render(request,'index.html')

def reg_view(request):
    if request.method=='POST':
        name=request.POST.get('name')
        mobile=request.POST.get('Mobile')
        email=request.POST.get('email')
        password=request.POST.get('password')
        
        # save the db
        obj=Reg_tbl.objects.create(
           name=name,
        #table_rows=html
           mobile=mobile,
           email=email,
           password=password
        )
        obj.save()
        return render(request,'login.html')

    return render(request,'reg.html')
ADMIN_EMAIL ='admin@gmail.com'
ADMIN_PWD='admin123'

def admin_home(request):
    return render(request,'admin_home.html')

def student_home(request):
    return render(request,'student_home.html')
    
def login_view(request):
    if request.method=='POST':
        email=request.POST.get('email')
        password=request.POST.get('password')
        if email==ADMIN_EMAIL and password==ADMIN_PWD:
            request.session['role']='admin'
            request.session['Email']=email
            return redirect('admin_home')

        obj=Reg_tbl.objects.filter(email=email,password=password)
        if obj.exists():
            user=obj.first()
            request.session['role']='user'
            request.session['mail']= user.email
            request.session['user_id']=user.id
            return redirect('student_home')
        else:
            msg='invalid mail and password'
            return render(request,'login.html',{'msg':msg})
    return render(request,'login.html')


def logout_view(request):
    request.session.flush()
    return redirect('login_view')


def room_manage(request):
    prdcts=Room_tbl.objects.all()
    return render(request,'room_manage.html',{'prdcts':prdcts})

def rmanage_admin(request):
    prdcts=Room_tbl.objects.all()
    return render(request,'rmanage_admin.html',{'prdcts':prdcts})

def add_student(request):
    if request.method=='POST':
        form=prdct_form(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('rmanage_admin')
    else:
            forms=prdct_form()
    return render(request,'add.html',{'forms':forms})

def delete_product(request,product_id):
    prdct=Room_tbl.objects.filter(id=product_id)
    if prdct.exists():
        prdct.delete()
        return redirect('rmanage_admin')
    
def edit_product(request,product_id):
    prdct=Room_tbl.objects.filter(id=product_id).first()
    if not prdct:
        return redirect('rmanage_admin')
    if request.method=='POST':
        form=prdct_form(request.POST,request.FILES,instance=prdct)
        if form.is_valid():
            form.save()
            return redirect('rmanage_admin')
    else: 
        forms=prdct_form(instance=prdct)
    return render(request,'edit.html',{'forms':forms})

#ANNOUNCEMENT

def announcement(request):
    announ=Announ_tbl.objects.all()
    return render(request,'announ_manage.html',{'announ':announ})

def announ_admin(request):
    announ=Announ_tbl.objects.all()
    return render(request,'announ_admin.html',{'announ':announ})

def add_announcement(request):
    if request.method=='POST':
        form=announ_form(request.POST)
        if form.is_valid():
            form.save()
        return redirect('announ_admin')
    else:
        forms=announ_form()
    return render(request,'add_announ.html',{'forms':forms})

def delete_announ(request,product_id):
    announ=Announ_tbl.objects.filter(id=product_id)
    if announ.exists():
        announ.delete()
        return redirect('announ_admin')
    
def edit_announ(request,product_id):
    announ=Announ_tbl.objects.filter(id=product_id).first()
    if not announ:
        return redirect('announ_admin')
    if request.method=='POST':
        form=announ_form(request.POST,request.FILES,instance=announ)
        if form.is_valid():
            form.save()
            return redirect('announ_admin')
    else: 
        forms=announ_form(instance=announ)
    return render(request,'add_announ.html',{'forms':forms})

#STUDENT

def student_add(request):
    student=Student.objects.all()
    return render(request,'stu_add.html',{'student':student})

def student_admin(request):
    student=Student.objects.all()
    return render(request,'student_admin.html',{'student':student})


def upload_stud(request):
    if request.method == 'POST':
        form = Student_form(request.POST, request.FILES)
        if form.is_valid():
            student = form.save(commit=False)

            # Generate username and random password
            username = student.email.split('@')[0]
            password = get_random_string(length=8)

            # Create Django user
            user = User.objects.create_user(
                username=username,
                email=student.email,
                password=password
            )

            # Link the Django user to student model
            student.user = user
            student.save()

            # Send email with credentials
            send_mail(
                subject='NOEL Hostel Login Credentials',
                message=(
                    f'Hello {student.name},\n\n'
                    f'Your account has been created successfully!\n\n'
                    f'Username: {username}\n'
                    f'Password: {password}\n\n'
                    f'Login at: http://yourdomain.com/login/'
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[student.email],
                fail_silently=False,
            )

            return redirect('student_admin')
    else:
        form = Student_form()

    return render(request, 'student_adding.html', {'forms': form})




def delete_stu(request,product_id):
    student=Student.objects.filter(id=product_id)
    if student.exists():
        student.delete()
        return redirect('student_admin')
    
def edit_stu(request,product_id):
    student=Student.objects.filter(id=product_id).first()
    if not student:
        return redirect('student_admin')
    if request.method=='POST':
        form=Student_form(request.POST,request.FILES,instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_admin')
    else: 
        forms=Student_form(instance=student)
    return render(request,'student_adding.html',{'forms':forms})

#complaints


def complaints(request):
    comp=Complaints.objects.all()
    return render(request,'complaint_add.html',{'comp':comp})

def complaint_admin(request):
    comp=Complaints.objects.all()
    return render(request,'complaint_admin.html',{'comp':comp})

def upload_complaint(request):
    if request.method=='POST':
        form=Complaint_form(request.POST,request.FILES)
        if form.is_valid():
            form.save()
        return redirect('complaint_admin')
    else:
            forms=Complaint_form()
    return render(request,'complaint_adding.html',{'forms':forms})

def delete_comp(request,product_id):
    comp=Complaints.objects.filter(id=product_id)
    if comp.exists():
        comp.delete()
        return redirect('complaint_admin')
    
def edit_comp(request,product_id):
    comp=Complaints.objects.filter(id=product_id).first()
    if not comp:
        return redirect('complaint_admin')
    if request.method=='POST':
        form=Complaint_form(request.POST,request.FILES,instance=comp)
        if form.is_valid():
            form.save()
            return redirect('complaint_admin')
    else: 
        forms=Complaint_form(instance=comp)
    return render(request,'complaint_adding.html',{'forms':forms})


