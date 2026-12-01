from django.urls import path
from notes import views
urlpatterns = [
    path('notes/',views.notes),
    path('view_notes/',views.view_notes),

]