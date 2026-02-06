from django.contrib import admin

from . models import Post
# Register your models here.

class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'create_at', 'time_of_read')
    search_fields = ('title', 'content')
    list_filter = ('create_at',)
    
admin.site.register(Post, PostAdmin)
