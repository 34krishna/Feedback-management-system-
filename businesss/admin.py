from django.contrib import admin
from .models import *

admin.site.register(User)
admin.site.register(TeamMember)
admin.site.register(Business)
admin.site.register(FeedbackForm)
admin.site.register(FeedbackQuestion)
admin.site.register(FeedbackResponse)
admin.site.register(Answer)