# portfolio/projectss/admin.py

from django.contrib import admin
from .models import Project

# Custom Admin Class define karein
# Is class ka istemaal Project model ke admin UI ko behtar banane ke liye hoga
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    # Yeh fields admin list view mein columns ke roop mein dikhenge
    list_display = ('title', 'technology') 
    
    # Isse aap admin panel mein title aur technology ke hisaab se search kar sakte hain
    search_fields = ('title', 'technology')

# Note: Puraani line jaise 'admin.site.register(Project)' ki ab zaroorat nahi hai.