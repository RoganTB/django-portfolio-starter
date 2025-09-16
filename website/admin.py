from django.contrib import admin
from .models import WorkExperience, Education, Project, Skill, Message

admin.site.register(Message)
admin.site.register(WorkExperience)
admin.site.register(Education)
admin.site.register(Project)
admin.site.register(Skill)