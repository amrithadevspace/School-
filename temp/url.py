from django.urls import path
from temp import views
urlpatterns = [
    path("home/",views.home),
    path("princi/",views.principal),
    path("teach/",views.teacher),
    path("stud/",views.student),

]