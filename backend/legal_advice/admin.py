from django.contrib import admin
from .models import LegalCategory, LegalSection, UserQuery, LegalAdvice, UserFeedback


@admin.register(LegalCategory)
class LegalCategoryAdmin(admin.ModelAdmin):
    """Admin interface for LegalCategory model"""
    
    list_display = ['name', 'get_sections_count', 'created_at', 'updated_at']
    list_filter = ['name', 'created_at']
    search_fields = ['name', 'description']
    readonly_fields = ['created_at', 'updated_at']
    
    def get_sections_count(self, obj):
        return obj.sections.count()
    get_sections_count.short_description = 'Sections Count'


@admin.register(LegalSection)
class LegalSectionAdmin(admin.ModelAdmin):
    """Admin interface for LegalSection model"""
    
    list_display = ['title', 'category', 'section_number', 'created_at']
    list_filter = ['category', 'created_at']
    search_fields = ['title', 'section_number', 'description']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('category', 'title', 'section_number')
        }),
        ('Content', {
            'fields': ('description', 'penalties', 'examples')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(UserQuery)
class UserQueryAdmin(admin.ModelAdmin):
    """Admin interface for UserQuery model"""
    
    list_display = ['title', 'user', 'status', 'priority', 'predicted_category', 'confidence_score', 'created_at']
    list_filter = ['status', 'priority', 'predicted_category', 'created_at']
    search_fields = ['title', 'description', 'user__username']
    readonly_fields = ['predicted_category', 'confidence_score', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Query Information', {
            'fields': ('user', 'title', 'description', 'priority', 'status')
        }),
        ('ML Analysis', {
            'fields': ('predicted_category', 'confidence_score'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user', 'predicted_category')


@admin.register(LegalAdvice)
class LegalAdviceAdmin(admin.ModelAdmin):
    """Admin interface for LegalAdvice model"""
    
    list_display = ['get_query_title', 'get_user', 'advice_type', 'created_at']
    list_filter = ['advice_type', 'created_at']
    search_fields = ['query__title', 'query__user__username', 'summary']
    readonly_fields = ['created_at', 'updated_at']
    filter_horizontal = ['applicable_sections']
    
    fieldsets = (
        ('Query Information', {
            'fields': ('query', 'advice_type')
        }),
        ('Advice Content', {
            'fields': ('summary', 'detailed_advice', 'applicable_sections')
        }),
        ('Additional Information', {
            'fields': ('possible_outcomes', 'recommended_actions', 'cultural_notes')
        }),
        ('Legal Disclaimer', {
            'fields': ('disclaimer',),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def get_query_title(self, obj):
        return obj.query.title[:50] + '...' if len(obj.query.title) > 50 else obj.query.title
    get_query_title.short_description = 'Query Title'
    
    def get_user(self, obj):
        return obj.query.user.username
    get_user.short_description = 'User'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('query__user')


@admin.register(UserFeedback)
class UserFeedbackAdmin(admin.ModelAdmin):
    """Admin interface for UserFeedback model"""
    
    list_display = ['get_advice_title', 'user', 'rating', 'helpful', 'created_at']
    list_filter = ['rating', 'helpful', 'created_at']
    search_fields = ['advice__query__title', 'user__username', 'comments']
    readonly_fields = ['created_at']
    
    fieldsets = (
        ('Feedback Information', {
            'fields': ('advice', 'user', 'rating', 'helpful')
        }),
        ('Comments', {
            'fields': ('comments',)
        }),
        ('Timestamp', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        })
    )
    
    def get_advice_title(self, obj):
        title = obj.advice.query.title
        return title[:50] + '...' if len(title) > 50 else title
    get_advice_title.short_description = 'Advice Title'
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('advice__query', 'user')


# Customize admin site headers
admin.site.site_header = "Legal Advice System Administration"
admin.site.site_title = "Legal Advice Admin"
admin.site.index_title = "Welcome to Legal Advice System Administration"