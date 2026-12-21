from .views import ProductViewSet
from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import login_view, signup_view
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('login/', login_view, name='login'),
    path('signup/', signup_view, name='signup'),
]

router = DefaultRouter()
router.register(
    'products',
    ProductViewSet)

urlpatterns = router.urls