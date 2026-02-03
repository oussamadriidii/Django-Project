from django.contrib import admin
from .models import *
from django.utils import timezone

# Register your models here.

class ConferenceDateFilter(admin.SimpleListFilter):
    title = 'Conference Date'
    parameter_name = 'conference_date'

    def lookups(self, request, model_admin):
        return [
            ('past', 'Past Conferences'), #conferences passées
            ('upcoming', 'Upcoming Conferences'), #conferences à venir
            ('ongoing', 'Ongoing Conferences'), #conferences en cours
        ]

    def queryset(self, request, queryset):
        today = timezone.now().date()
        if self.value() == 'past':
            return queryset.filter(end_date__lt=today) #selectionner les conferences dont la date de fin est inférieure à aujourd'hui
        if self.value() == 'upcoming':
            return queryset.filter(start_date__gt=today)#selectionner les conferences dont la date de début est supérieure à aujourd'hui
        if self.value() == 'ongoing':
            return queryset.filter(start_date__lte=today, end_date__gte=today) #selectionner les conferences dont la date de début est inférieure ou égale à aujourd'hui et la date de fin est supérieure ou égale à aujourd'hui

class ConferenceAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'start_date', 'end_date')
    search_fields = ('name', 'theme', 'location') #Ajout d'un champ de recherche pour le nom, le thème et le lieu
    list_filter = ('theme', 'location', ConferenceDateFilter) #ajout de filtres pour le thème et le lieu
    list_per_page = 1  # Pagination : afficher 10 conférences par page
    ordering = ('-start_date',)  # Trier par date de début décroissante
admin.site.register(Conference, ConferenceAdmin)

@admin.register(Sunbmissions)

class SunbmissionsAdmin(admin.ModelAdmin):
    actions = ['set_payed','set_umpayed']

    def set_payed(self, request, queryset):
        queryset.update(payed=True)
        self.message_user(request, "Selected submissions have been marked as payed.")
    set_payed.short_description = "Mark selected submissions as payed"

    def set_umpayed(self, request, queryset):
        queryset.update(payed=False)
        self.message_user(request, "Selected submissions have been marked as uumpayed.")
    set_umpayed.short_description = "Mark selected submissions as umpayed"

    list_display = ('title', 'user', 'conference', 'status', 'Sunbmissions_date', 'payed')
    search_fields = ('title', 'user__username', 'conference__name')  # Ajout d'un champ de recherche pour le titre, l'utilisateur et la conférence
    list_filter = ('status', 'payed')  # Ajout de filtres pour le statut et le paiement
    list_per_page = 10  # Pagination : afficher 10 soumissions par page
    ordering = ('-Sunbmissions_date','title')  # Trier par date de soumission décroissante
    list_editable = ('status',)

    #fields = ('title', 'abstract', 'file_upload', 'user', 'conference', 'status', 'Sunbmissions_date', 'payed')
    fieldsets = (
        ('Submission Details', {  
            'fields': ('title', 'abstract', 'paper', 'keywords')
        }),
        ('Status Information', {
            'fields': ('status', 'payed')
        }),
        ('Associations', {
            'fields': ('conference', 'user')
        }),
    )

admin.site.register(Organizing_committee)

