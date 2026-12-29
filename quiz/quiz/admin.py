from django.contrib import admin

from .models import mym_Choice, mym_Question


class ChoiceInline(admin.TabularInline):
    model = mym_Choice
    extra = 3


class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]


admin.site.register(mym_Choice)
admin.site.register(mym_Question, QuestionAdmin)