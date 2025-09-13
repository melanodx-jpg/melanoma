from django.contrib import admin

from MelanoDXApp.models import *

# Register your models here.
admin.site.register(UserTable)
admin.site.register(LoginTable)
admin.site.register(ImageTable)
admin.site.register(ReportTable)
admin.site.register(ComplaintTable)
admin.site.register(FeedbackTable)