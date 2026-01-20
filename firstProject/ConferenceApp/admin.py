from django.contrib import admin
from .models import *

# Register your models here.

class ConferenceAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'start_date', 'end_date')
    search_fields = ('name', 'theme', 'location') #Ajout d'un champ de recherche pour le nom, le thème et le lieu
    list_filter = ('theme', 'location') #ajout de filtres pour le thème et le lieu

admin.site.register(Conference, ConferenceAdmin)
admin.site.register(Organizing_committee)
admin.site.register(Sunbmissions)
