from django import forms # Import the Django forms module
from .models import Survey, Question, Choice, Response # Import the Survey , Question, Choice, and Response models.
from .widgets import CustomRadioSelect

class SurveyForm(forms.Form): # Define a form class SurveyForm that inherits from forms.Form.
    def __init__(self, survey, user, *args, **kwargs): # constructor method that initializes the form with a survey and user.
        initial = kwargs.pop('initial', {}) # extract initial data from kwargs or sets it to an empty dictionary if not provided.
        self.survey = survey
        self.user = user
        self.sections_with_questions = []
        super(SurveyForm, self).__init__(*args, **kwargs) # call the parent class's __init__ method.

        self.fields['user_name'] = forms.CharField(
            widget=forms.TextInput(attrs={'class': 'formControl', 'placeholder': 'Enter your Fullname'}),
            help_text=None,
            initial=initial.get("user_name")
        )
        
        self.fields['user_phone'] = forms.IntegerField(
            widget=forms.NumberInput(attrs={'class': 'formControl', 'placeholder': 'Enter your Phonenumber'}),
            help_text=None,
            initial=initial.get("user_phone")
        )
        
        GENDER_CHOICES = [
            ('Male', 'Male'),
            ('Female', 'Female'),
            ('Prefer not to say', 'Prefer not to say'),
            ('Other', 'Other'),
        ]
        self.fields['user_gender'] = forms.ChoiceField(
                    choices=GENDER_CHOICES,
                    widget=CustomRadioSelect(attrs={'class': 'inputRadio'}),
                    # initial=initial_value
                    initial=initial.get("user_gender")
                )
        
        self.fields[f'user_gender_others'] = forms.CharField(
                    required=False,
                    widget=forms.TextInput(attrs={'placeholder': 'Please specify if others', 'class': 'formControl', 'id': 'user_gender_others'}),
                    label='',
                    initial=initial.get("user_gender_others")
                )

        for section in survey.sections.all(): # Loop through all sections in the survey.
            questions = [] # Create a questions list that instantiata to an empty list whenever we have a new section.
            for question in section.questions.all(): # Loop through all questions in the section.
                field_name = f'question_{question.id}' # Define a field name using the question's id.
                field_name_others = f'{field_name}_others' # Define a field name using the question's id.
                try:
                    response = Response.objects.get(respondent=user, question=question)
                    # initial_value = response.choice.id
                    initial[field_name] = response.choice.id
                    if response.other_text:
                        initial[f'{field_name}_others'] = response.other_text
                except Response.DoesNotExist:
                    initial[field_name] = None
                    # initial_value = None

                
                # Add a ChoiceField for the question with radio buttons, setting initial values and labels.
                self.fields[field_name] = forms.ChoiceField(
                    label=question.question_text,
                    choices=[(choice.id, choice.choice_text) for choice in question.choices.all()],
                    widget=CustomRadioSelect(attrs={'class': 'inputRadio'}),
                    # initial=initial_value
                    initial=initial.get(field_name)
                )
                
                # Add an additional field for "Others"
                self.fields[f'{field_name}_others'] = forms.CharField(
                    required=False,
                    widget=forms.TextInput(attrs={'placeholder': 'Please specify if others', 'class': 'formControl', 'id': f'{field_name}_others'}),
                    label='',
                    initial=initial.get(field_name_others)
                )
                questions.append(self[field_name]) # add the field name to the question list
                questions.append(self[field_name_others]) # add the others field name to the question list
            self.sections_with_questions.append({ # create a list of dictionary containing the section object and the questions.
                'section': section,
                'questions': questions,
            })
            
        # Adding the additional comment field
        self.fields['additional_comment'] = forms.CharField(
            widget=forms.Textarea(attrs={'class': 'textarea', 'cols': "30", 'rows': "5", 'placeholder': 'Additional Comments',}),
            label="What other things would you like your roommate to know about you:",
            required=False,
            initial=initial.get("additional_comment")
        )

    def get_survey_title(self): # A function to return the survey title
        return self.survey.title

    def get_sections_with_questions(self): # A function to return the section and the questions contained in the section
        return self.sections_with_questions


class FeedbackForm(forms.Form):
    # Adding the additional comment field
        feedback = forms.CharField(
            widget=forms.Textarea(attrs={'class': 'textarea', 'cols': "30", 'rows': "5", 'placeholder': 'Describe your experience',}),
            label="",
            required=True,
        )