from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views


# 1. Router ki machine start karein
router = DefaultRouter()

# 2. Apne ViewSet ko Router mein register karein
# ('students' URL ka naam hai, aur views.StudentViewSet hamari class hai)
router.register('students', views.StudentViewSet, basename='student'),
router.register('products',views.productviewset,basename='Product')

# 3. Router ke banaye hue URLs ko urlpatterns mein daal dein
urlpatterns = [
    path('', include(router.urls)), 
]