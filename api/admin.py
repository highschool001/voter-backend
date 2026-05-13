from django.contrib import admin
from .models import Voter, CollectionCenter, PollingUnit, QueueReport, VoterAssignment

@admin.register(Voter)
class VoterAdmin(admin.ModelAdmin):
    list_display = ['vin', 'full_name', 'state', 'lga']
    search_fields = ['vin', 'full_name']

@admin.register(CollectionCenter)
class CollectionCenterAdmin(admin.ModelAdmin):
    list_display = ['center_id', 'name', 'is_active']
    search_fields = ['name', 'center_id']

@admin.register(PollingUnit)
class PollingUnitAdmin(admin.ModelAdmin):
    list_display = ['pu_code', 'name', 'ward', 'lga']
    search_fields = ['pu_code', 'name']

@admin.register(QueueReport)
class QueueReportAdmin(admin.ModelAdmin):
    list_display = ['report_id', 'center', 'status', 'is_verified', 'reported_at']
    list_filter = ['status', 'is_verified']

@admin.register(VoterAssignment)
class VoterAssignmentAdmin(admin.ModelAdmin):
    list_display = ['voter', 'collection_center', 'polling_unit']
    search_fields = ['voter__vin', 'voter__full_name']