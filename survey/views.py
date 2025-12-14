from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import SurveyForm, FeedbackForm # Import the SurveyForm from forms.py.
from .models import Survey, Question, Response, Choice, Comment, Feedback # Import the Survey , Question, Choice, and Response models.
from django.contrib.auth.models import User
from users.models import Profile
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

@login_required
def survey_view(request, survey_id): # Define the survey_view view function, which handles displaying and processing the survey form.
    survey = Survey.objects.get(id=survey_id) # Fetch the survey by ID or returns a 404 error if not found.
    user = request.user # Get the currently logged-in user.
    

    if request.method == 'POST': # Check if the request method is POST (form submission).
        form = SurveyForm(survey, user, request.POST) # Initializes the form with POST data.
        if form.is_valid(): # If the form is valid.
            for field_name, value in form.cleaned_data.items(): # Loop through the cleaned data (submitted form data).
                
                if field_name.startswith('user_'):
                    full_name = form.cleaned_data.get('user_name')
                    phone_number = form.cleaned_data.get('user_phone')
                    gender = form.cleaned_data.get('user_gender')
                    
                    if gender == 'Other':
                        other_gender = form.cleaned_data.get('user_gender_others')
                    else:
                        other_gender = None
                        
                    # Check if the user has already responded to this question (Create or update the response)
                    profile, created = Profile.objects.update_or_create( # Update or create the response with the chosen choice.
                        user=user, 
                        defaults={'other_gender':other_gender, 'full_name':full_name, 'phone_number':phone_number, 'gender':gender},
                    )
                       
                if field_name.startswith('question_') and not field_name.endswith('_others'): # Checks if the field name corresponds to a question
                    question_id = field_name.split('_')[1] # Extract the question ID from the field name.
                    question = Question.objects.get(id=question_id) # Fetch the corresponding question.
                    choice = Choice.objects.get(id=value) # Fetch the corresponding choice.
                    
                    if "Other" in choice.choice_text:
                        other_text = form.cleaned_data.get(f'question_{question_id}_others')
                    else:
                        other_text = None  

                    # Check if the user has already responded to this question (Create or update the response)
                    response, created = Response.objects.update_or_create( # Update or create the response with the chosen choice.
                        respondent=user,
                        question=question,
                        defaults={'other_text': other_text, 'choice':choice},
                    )
                    
                if field_name == 'additional_comment':
                    # Handle the additional comment field
                    comment, created = Comment.objects.update_or_create( # Update or create the response with the chosen choice.
                        respondent=user,
                        defaults={'additional_comment': form.cleaned_data.get('additional_comment')},
                    )
                    
            return redirect('survey:thanks') # Redirects to a thank you page.
    else:
        initial_data = {} # Create an empty dictionary to store the response
        # Fetch existing responses
        
        profile_data = Profile.objects.filter(user=user).values()
        for profile in profile_data:
            initial_data["user_name"] = profile["full_name"]
            initial_data["user_phone"] = profile["phone_number"]
            initial_data["user_gender"] = profile["gender"]
            if profile["other_gender"]:
                initial_data["user_gender_others"] = profile["other_gender"]
            print(profile)
        
        user_responses = Response.objects.filter(respondent=user, question__section__survey=survey) # Get the user response from the database using a chain lookup that follows the relationships from one model to another
        for response in user_responses: # Loop through the responses
            question_id = f'question_{response.question.id}' # Get the question id
            initial_data[question_id] = response.choice.id # Store the response in initial_data wher the key is the field name and value is the choice id
            if response.other_text:
                initial_data[f'{question_id}_others'] = response.other_text
                
        additional_comment = Comment.objects.filter(respondent=user).values()
        for comment in additional_comment:
            initial_data["additional_comment"] = comment["additional_comment"]
        
        form = SurveyForm(survey, user, initial=initial_data) # Initializes the form with the initial data.

    context = {
        'form': form,
        'survey_title': form.get_survey_title(),
        'sections_with_questions': form.get_sections_with_questions()
    }

    # return render(request, 'survey/survey_form.html', context)
    return render(request, 'survey/form.html', context)

@login_required
def user_responses_view(request, user_id): # Function to display user responses
    user = get_object_or_404(User, id=user_id) # Get the corresponding user or returns a 404 error if not found.
    responses = Response.objects.filter(respondent=user).select_related('question', 'choice') # retrieve the Response objects that match the filter criteria and also fetches the related Question and Choice objects in a single query.
    
    context = {
        'user': user,
        'responses': responses
    }
    return render(request, 'survey/user_responses.html', context)

@login_required
def recommend_matches(request):
    logged_in_user = request.user
    
    # Fetch all user and their preferences
    users = User.objects.all()
    preferences = Response.objects.all()
    
    # Create a DataFrame to store user preferences
    data = []
    for user in users:
        user_preferences = preferences.filter(respondent=user).values_list('choice__choice_text', 'other_text')
        preferences_list = []
        for pref in user_preferences:
            if pref[0] == 'Other' and pref[1]:
                preferences_list.append(pref[1])
            else:
                preferences_list.append(pref[0])
        data.append([user.username, preferences_list])
    df = pd.DataFrame(data, columns=['username', 'preferences'])
        
    # Create a binary preference matrix
    all_preferences = set(pref for sublist in df['preferences'] for pref in sublist)
    for pref in all_preferences:
        df[pref] = df['preferences'].apply(lambda x: 1 if pref in x else 0)

    df = df.drop(columns=['preferences'])
    
    # Compute similarity matrix, by converting the DataFrame to a numpy array
    similarity_matrix = cosine_similarity(df.drop(columns=['username']).values)
    
    # Get similarity scores for the logged-in user
    user_index = df[df['username'] == logged_in_user.username].index[0]
    similarity_scores = list(enumerate(similarity_matrix[user_index]))
    
    # Sort by similarity scores
    similarity_scores = sorted(similarity_scores, key=lambda x: x[1], reverse=True)
    
    # Get top N matches
    top_n_matches = [(df.iloc[i[0]]['username'], round(i[1] * 100, 2)) for i in similarity_scores[1:6]]  # Top 5 matches
    
    return render(request, 'survey/recommendations.html', {'matches': top_n_matches})
    
@login_required
def thanks_view(request):
    return render(request, 'survey/thanks.html')

@login_required
def feedback_view(request):
    user = request.user
    feedbacks = Feedback.objects.all().values()
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            user_feedback = form.cleaned_data.get("feedback")
            feedback = Feedback(respondent=user, feedback=user_feedback)
            feedback.save()
            return redirect('survey:thanks') # Redirects to a thank you page.
    else:
        form = FeedbackForm()
    return render(request, 'survey/feedback.html', {"form": form, "feedbacks": feedbacks})
            
            