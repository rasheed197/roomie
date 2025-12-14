from django.urls import path
from . import views
from django.contrib import admin

app_name = 'survey'

urlpatterns = [
    path('<int:survey_id>/', views.survey_view, name='survey_form'),
    path('thanks/', views.thanks_view, name='thanks'),
    path('respondent/<int:user_id>/responses/', views.user_responses_view, name='user_responses'),
    path('recommendations', views.recommend_matches, name='recommendations'),
    path('feedback/', views.feedback_view, name='feedback'),
]

admin.site.site_header = 'Roommate Recommender System'                    # default: "Django Administration"
admin.site.index_title = 'Features Area'                 # default: "Site administration"
admin.site.site_title = 'Admin Site' # default: "Django site admin"