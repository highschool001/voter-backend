from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'voters', views.VoterViewSet)
router.register(r'centers', views.CollectionCenterViewSet)
router.register(r'polling-units', views.PollingUnitViewSet)
router.register(r'reports', views.QueueReportViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('voter/<str:vin>/', views.get_voter_info, name='voter-info'),
    path('submit-report/', views.submit_queue_report, name='submit-report'),
    path('centers-list/', views.get_centers, name='centers-list'),
    path('recent-reports/', views.get_recent_reports, name='recent-reports'),
    path('register-admin/', views.register_admin, name='register-admin'),
]