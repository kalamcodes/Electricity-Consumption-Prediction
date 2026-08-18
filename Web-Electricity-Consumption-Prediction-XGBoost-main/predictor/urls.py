from django.urls import path
from . import views


urlpatterns = [

    # Dashboard
    path(
        "",
        views.dashboard,
        name="dashboard"
    ),

    # Prediction
    path(
        "prediction/",
        views.prediction,
        name="prediction"
    ),

    # Evaluation
    path(
        "evaluation/",
        views.evaluation,
        name="evaluation"
    ),

]