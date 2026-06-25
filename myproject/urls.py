from django.contrib import admin
from django.urls import path, include # include ko import karna na bhoolein
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('api.urls')), # api app ke urls ko yahan jod diya
    
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'), # Login kar ke 2 tokens lene ke liye
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'), # Purana token de kar naya lene ke

    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'), 


]
