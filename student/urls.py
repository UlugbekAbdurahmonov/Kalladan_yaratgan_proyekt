from django.urls import path
from .views import StudentListApiView, StudentDeteilApiView, \
    StudentUpdateApiView, StudentDeleteApiView, StudentCreateApiView, StudentMixedApiView

urlpatterns = [
    path('Students/', StudentListApiView.as_view()),
    path('deteil/<int:pk>/', StudentDeteilApiView.as_view()),
    path('update/<int:pk>/', StudentUpdateApiView.as_view()),
    path('delete/<int:pk>/', StudentDeleteApiView.as_view()),
    path('create/', StudentCreateApiView.as_view()),
    path('mixed/', StudentMixedApiView.as_view())
]
