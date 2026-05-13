from rest_framework import serializers
from .models import Voter, CollectionCenter, PollingUnit, QueueReport, VoterAssignment

class VoterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Voter
        fields = '__all__'

class CollectionCenterSerializer(serializers.ModelSerializer):
    class Meta:
        model = CollectionCenter
        fields = '__all__'

class PollingUnitSerializer(serializers.ModelSerializer):
    class Meta:
        model = PollingUnit
        fields = '__all__'

class QueueReportSerializer(serializers.ModelSerializer):
    center_name = serializers.CharField(source='center.name', read_only=True)
    
    class Meta:
        model = QueueReport
        fields = '__all__'

class VoterAssignmentSerializer(serializers.ModelSerializer):
    voter_name = serializers.CharField(source='voter.full_name', read_only=True)
    center_name = serializers.CharField(source='collection_center.name', read_only=True)
    pu_name = serializers.CharField(source='polling_unit.name', read_only=True)
    
    class Meta:
        model = VoterAssignment
        fields = '__all__'