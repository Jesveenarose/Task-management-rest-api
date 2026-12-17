from rest_framework import viewsets, generics, permissions
from django.contrib.auth.models import User
from .models import Task
from .serializers import TaskSerializer, UserSerializer

class RegisterUserView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(user=self.request.user).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
import os
from dotenv import load_dotenv
from google import genai
from rest_framework.decorators import api_view
from rest_framework.response import Response

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

@api_view(['POST'])
def generate_ai_tasks(request):
    user_text = request.data.get('text', '')
    if not user_text:
        return Response({'error': 'Please provide some text'}, status=400)

    prompt = f"Extract 3 to 5 clear, actionable task titles from this text. Return only a simple list:\n{user_text}"
    response = client.models.generate_content(
        model='gemini-3.5-flash',
        contents=prompt,
    )
    return Response({'suggested_tasks': response.text})