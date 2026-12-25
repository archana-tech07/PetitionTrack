from django.contrib import admin
from .models import Petition
@admin.register(Petition)
class PetitionAdmin(admin.ModelAdmin):
    list_display=("petition_id","citizen_name","category","status","assigned_official","created_at")
    list_filter=("status","category")
    search_fields=("petition_id","citizen_name","village","subject")
    readonly_fields=("petition_id","created_at","updated_at")
