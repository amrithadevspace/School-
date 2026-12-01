from django.urls import path
from notification import views
urlpatterns = [
    path('notifi/',views.notification),
    path('view_notifi/',views.view_notification)

]