from django.urls import path
from . import views
app_name = 'cards'

urlpatterns = [
    path('', views.DeckListView.as_view(), name='deck_list'),
    path('decks/<int:pk>/', views.DeckDetailView.as_view(), name='deck_detail'),
    path('decks/<int:pk>/study/', views.StudyView.as_view(), name='study'),
    path('decks/<int:pk>/study/result/', views.study_result, name='study_result'),
    path('decks/<int:pk>/reset/', views.reset_progress, name='reset_progress'),
    path('decks/<int:pk>/summary/', views.study_summary, name='study_summary'),
]
