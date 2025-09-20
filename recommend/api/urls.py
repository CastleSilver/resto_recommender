from django.urls import path
from .views import RestoRecommendView

urlpatterns = [
    path('resto_recommend/', RestoRecommendView.as_view(), name='resto_recommend'),
]