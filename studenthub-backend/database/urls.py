from django.urls import path
from .views import *

urlpatterns = [

    path('login/', login_view),
    path('signup/', signup),

    path('subjects/', subjects),
    path('subjects/<int:pk>/resources/', subject_resources),

    path('add-subject/', add_subject),
    path('delete-subject/<int:pk>/', delete_subject),

    path('add-resource/', add_resource),

    path('delete-resource/<int:id>/', delete_resource),

]