from django.urls import path
from complaint import views
urlpatterns=[
     path('post_com/',views.complaint),
     path('view_com/',views.view_complaint),
     path('repl/<int:idd>',views.reply),
     path('view_rep/',views.view_reply),
     ]
