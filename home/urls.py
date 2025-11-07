from django.urls import path,include
from .import views

urlpatterns = [
    path('',views.index),
    path('reg_view',views.reg_view,name='reg_view'),
    path('login_view',views.login_view,name='login_view'),
    path('logout_view',views.logout_view,name='logout_view'),
    path('admin_home',views.admin_home,name='admin_home'),
    path('student_home',views.student_home,name='student_home'),
    path('room_manage',views.room_manage,name='room_manage'),
    path('rmanage_admin',views.rmanage_admin,name='rmanage_admin'),
    path('add_student',views.add_student,name='add_student'),
    path('delete_product/<int:product_id>/',views.delete_product,name='delete_product'),
    path('edit_product/<int:product_id>/',views.edit_product,name='edit_product'),
    path('announcement',views.announcement,name='announcement'),
    path('announ_admin',views.announ_admin,name='announ_admin'),
    path('add_announcement',views.add_announcement,name='add_announcement'),
    path('delete_announ/<int:product_id>/',views.delete_announ,name='delete_announ'),
    path('edit_announ/<int:product_id>/',views.edit_announ,name='edit_announ'),
    path('student_add',views.student_add,name='student_add'),
    path('student_admin',views.student_admin,name='student_admin'),
    path('upload_stud',views.upload_stud,name='upload_stud'),
    path('delete_stu/<int:product_id>/',views.delete_stu,name='delete_stu'),
    path('edit_stu/<int:product_id>/',views.edit_stu,name='edit_stu'),
    path('complaints',views.complaints,name='complaints'),
    path('complaint_admin',views.complaint_admin,name='complaint_admin'),
    path('upload_complaint',views.upload_complaint,name='upload_complaint'),
    path('delete_comp/<int:product_id>/',views.delete_comp,name='delete_comp'),
    path('edit_comp/<int:product_id>/',views.edit_comp,name='edit_comp')    

    
    
]


