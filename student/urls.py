from django.urls import path
from student import views

app_name = 'student'

urlpatterns = [
    path('student_home/', views.StudentView.as_view(), name='stud_home'),
    path('department_home/', views.DeptView.as_view(), name='dep_home'),
    path('office_home/', views.OfficeView.as_view(), name='off_home'),
    path('hod_home/', views.HodView.as_view(), name='hod_home'),
    path('requisition_apply/', views.form_submit, name='form_submit'),
    path('accept_reject/', views.accept_reject, name='accept_reject'),
]