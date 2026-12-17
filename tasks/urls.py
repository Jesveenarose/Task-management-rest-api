from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import generate_ai_tasks,TaskViewSet, RegisterUserView

router = DefaultRouter()
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = [
    path('api/ai-tasks/', generate_ai_tasks, name='ai-tasks'),
    path('', include(router.urls)),
    path('register/', RegisterUserView.as_view(), name='register'),
]