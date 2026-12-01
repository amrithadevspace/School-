from django.urls import path
from teacher import views
urlpatterns = [
    path('teach/',views.teacher),
    path('man_teach/',views.manage_teacher),
    path('accept/<int:idd>',views.accept),
    path('reject/<int:idd>',views.reject),

]