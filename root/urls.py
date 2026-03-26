from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path

from app.views import (
    IndexView, CourseListView, CourseDetailView,
    MentorsView, PortfolioView, TeamView, ContactView
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexView.as_view(), name='index'),
    path('courses/', CourseListView.as_view(), name='courses'),
    path('courses/<slug:slug>/', CourseDetailView.as_view(), name='course_detail'),
    path('mentors/', MentorsView.as_view(), name='mentors'),
    path('portfolio/', PortfolioView.as_view(), name='portfolio'),
    path('team/', TeamView.as_view(), name='team'),
    path('contact/', ContactView.as_view(), name='contact'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
