from django.shortcuts import get_object_or_404
from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from rest_framework_simplejwt.tokens import RefreshToken
import uuid
from django.utils import timezone

from .models import Voter, CollectionCenter, PollingUnit, QueueReport, VoterAssignment
from .serializers import (
    VoterSerializer, CollectionCenterSerializer, PollingUnitSerializer,
    QueueReportSerializer, VoterAssignmentSerializer
)

class VoterViewSet(viewsets.ModelViewSet):
    queryset = Voter.objects.all()
    serializer_class = VoterSerializer
    permission_classes = [IsAuthenticated]

class CollectionCenterViewSet(viewsets.ModelViewSet):
    queryset = CollectionCenter.objects.all()
    serializer_class = CollectionCenterSerializer
    permission_classes = [IsAuthenticated]

class PollingUnitViewSet(viewsets.ModelViewSet):
    queryset = PollingUnit.objects.all()
    serializer_class = PollingUnitSerializer
    permission_classes = [IsAuthenticated]

class QueueReportViewSet(viewsets.ModelViewSet):
    queryset = QueueReport.objects.all()
    serializer_class = QueueReportSerializer
    permission_classes = [IsAuthenticated]

@api_view(['GET'])
@permission_classes([AllowAny])
def get_voter_info(request, vin):
    """Get voter information by VIN"""
    try:
        assignment = VoterAssignment.objects.select_related(
            'voter', 'collection_center', 'polling_unit'
        ).get(voter__vin=vin)
        
        latest_report = QueueReport.objects.filter(
            center=assignment.collection_center
        ).order_by('-reported_at').first()
        
        data = {
            'vin': assignment.voter.vin,
            'name': assignment.voter.full_name,
            'state': assignment.voter.state,
            'lga': assignment.voter.lga,
            'center_name': assignment.collection_center.name,
            'center_address': assignment.collection_center.address,
            'center_latitude': str(assignment.collection_center.latitude),
            'center_longitude': str(assignment.collection_center.longitude),
            'queue_status': latest_report.status if latest_report else 'MODERATE',
            'wait_time': latest_report.wait_time_minutes if latest_report else 45,
            'pu_name': assignment.polling_unit.name,
            'pu_code': assignment.polling_unit.pu_code,
        }
        
        return Response(data)
    
    except VoterAssignment.DoesNotExist:
        return Response({'error': 'VIN not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['POST'])
@permission_classes([AllowAny])
def submit_queue_report(request):
    """Submit a queue report"""
    try:
        center = CollectionCenter.objects.get(center_id=request.data.get('center_id'))
        
        report_id = f"REP-{uuid.uuid4().hex[:8].upper()}"
        
        report = QueueReport.objects.create(
            report_id=report_id,
            center=center,
            status=request.data.get('status'),
            wait_time_minutes=int(request.data.get('wait_time', 30)),
            reporter_name=request.data.get('reporter_name', ''),
            reporter_phone=request.data.get('reporter_phone', ''),
            comments=request.data.get('comments', ''),
            is_verified=False
        )
        
        serializer = QueueReportSerializer(report)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
    except CollectionCenter.DoesNotExist:
        return Response({'error': 'Center not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_centers(request):
    """Get all collection centers"""
    centers = CollectionCenter.objects.filter(is_active=True)
    serializer = CollectionCenterSerializer(centers, many=True)
    return Response(serializer.data)

@api_view(['GET'])
@permission_classes([AllowAny])
def get_recent_reports(request):
    """Get recent verified reports"""
    reports = QueueReport.objects.filter(is_verified=True)[:20]
    serializer = QueueReportSerializer(reports, many=True)
    return Response(serializer.data)

@api_view(['POST'])
def register_admin(request):
    """Register a new admin user"""
    username = request.data.get('username')
    password = request.data.get('password')
    email = request.data.get('email', '')
    
    if User.objects.filter(username=username).exists():
        return Response({'error': 'Username already exists'}, status=status.HTTP_400_BAD_REQUEST)
    
    user = User.objects.create_user(username=username, password=password, email=email)
    user.is_staff = True
    user.save()
    
    refresh = RefreshToken.for_user(user)
    return Response({
        'refresh': str(refresh),
        'access': str(refresh.access_token),
    })