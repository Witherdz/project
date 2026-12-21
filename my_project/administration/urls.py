from django.urls import path
#from .views import get_products, create_product, update_product, delete_product
from django.contrib.auth import views as auth_views
from .views import login_view
from .views import ProductViewSet
from rest_framework.routers import DefaultRouter

urlpatterns = [
    #path('products/', get_products, name='get_products'),
    #path('products/create/', create_product, name='create_product'),
    #path('products/<int:id>/update/', update_product, name='update_product'),
    #path('products/<int:id>/delete/', delete_product, name='delete_product'),
    path('login/',auth_views.LoginViews.as_view(),name='login'),
]



router = DefaultRouter()

router.register(
    'products',
    ProductViewSet
)

urlpatterns = router.urls