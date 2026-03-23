from django.urls import path
from users import views as UserView
from rest_framework_simplejwt.views import TokenObtainPairView,TokenRefreshView
from products import views as ProductView

urlpatterns = [
    path('register/', UserView.RegisterView.as_view()),

    # USER APIs
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', UserView.ProfileView.as_view()),

    #Product APIs
    #product list
    path('products/', ProductView.ProductListView.as_view()),
    #product detail
    path('products/<int:pk>/', ProductView.ProductDetail.as_view()),
]