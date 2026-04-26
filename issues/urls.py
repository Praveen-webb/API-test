from django.urls import path
from .views import issue_list, update_issue

urlpatterns = [
    path('issues/', issue_list),
    path('issues/<uuid:pk>/', update_issue),
]
