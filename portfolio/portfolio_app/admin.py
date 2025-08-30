# portfolio_app/admin.py
from django.contrib import admin
from .models import Project, BlogPost  # Correctly import BlogPost

class ProjectAdmin(admin.ModelAdmin):
    # Removed 'created_at' from list_display
    list_display = ('title', 'tech_stack', 'github_url', 'demo_url', 'image')  # Fields to display in the list view
    search_fields = ('title', 'tech_stack')  # Enable searching by title and tech stack
    list_filter = ('tech_stack',)  # Enable filtering by tech_stack

class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')  # Fields to display in the list view
    search_fields = ('title',)  # Enable searching by title
    ordering = ('created_at',)  # Default ordering by creation date

# Register models with customized admin classes
admin.site.register(Project, ProjectAdmin)
admin.site.register(BlogPost, BlogPostAdmin)
