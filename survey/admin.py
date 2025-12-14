from django.contrib import admin
from .models import Survey, Section, Question, Choice, Response, Comment, Feedback

# Register your models here.

# In Django admin, inline models are used to include a model as part of another model's admin interface, 
# allowing you to edit related objects in the same form.

class QuestionInline(admin.TabularInline): 
    # In Django admin, inline models are used to include a model as part of another model's admin interface, 
    # allowing you to edit related objects in the same form.
    
    model = Question # Specifies that this inline is for the Question model.
    show_change_link = True 
    #  This option adds a link to the admin change page for each related object, 
    # making it easy to navigate to the individual object’s admin page.
    
class ChoiceInline(admin.TabularInline):
    model = Choice
    
class SectionInline(admin.TabularInline):
    model = Section

class SectionAdmin(admin.ModelAdmin): # This is the base class for customizing the admin interface for a model.
    inlines = [ #This adds the QuestionInline to the SectionAdmin interface
        QuestionInline
    ]
    
class SurveyAdmin(admin.ModelAdmin):
    inlines = [
        SectionInline
    ]
    
class QuestionsAdmin(admin.ModelAdmin):
    inlines = [
        ChoiceInline
    ]

class ResponseAdmin(admin.ModelAdmin):
    list_display = ('respondent', 'question', 'choice', 'other_text')

admin.site.register(Survey, SurveyAdmin) # Registers the Survey model with custom admin settings defined in SurveyAdmin
admin.site.register(Section, SectionAdmin)
admin.site.register(Question, QuestionsAdmin)
admin.site.register(Choice)
admin.site.register(Response, ResponseAdmin)
admin.site.register(Comment)
admin.site.register(Feedback)
