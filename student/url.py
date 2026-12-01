from django.urls import path
from student import views
urlpatterns = [
    path('student/',views.student),
    path('man_student/',views.manage_student),
    path('accept/<int:idd>',views.accept),
    path ('reject/<int:idd>',views.reject),
    path('update/<int:idd>',views.update),
    path('view_update/',views.view_update),

]