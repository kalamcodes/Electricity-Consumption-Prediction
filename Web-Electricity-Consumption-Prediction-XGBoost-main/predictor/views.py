import pandas as pd

from django.shortcuts import render

from .ml_model import (
    model,
    features,
    evaluation_data
)


# ==========================================================
# DASHBOARD
# ==========================================================

def dashboard(request):

    metrics = evaluation_data["metrics"]

    context = {

        "metrics": metrics,

        "total_records":
            evaluation_data["total_records"],

        "training_records":
            evaluation_data["training_records"],

        "testing_records":
            evaluation_data["testing_records"],

        "feature_count":
            evaluation_data["feature_count"],

    }

    return render(
        request,
        "predictor/dashboard.html",
        context
    )


# ==========================================================
# PREDICTION
# ==========================================================

def prediction(request):

    prediction_result = None

    error_message = None

    # Store submitted values so that the form
    # doesn't become empty after an error.
    form_data = {}


    # ======================================================
    # HANDLE POST REQUEST
    # ======================================================

    if request.method == "POST":

        try:

            # ------------------------------------------------
            # GET FORM VALUES
            # ------------------------------------------------

            temperature = float(
                request.POST.get("temperature")
            )

            humidity = float(
                request.POST.get("humidity")
            )

            wind_speed = float(
                request.POST.get("wind_speed")
            )

            avg_past_consumption = float(
                request.POST.get(
                    "avg_past_consumption"
                )
            )

            year = int(
                request.POST.get("year")
            )

            month = int(
                request.POST.get("month")
            )

            day = int(
                request.POST.get("day")
            )

            hour = int(
                request.POST.get("hour")
            )

            minute = int(
                request.POST.get("minute")
            )

            day_of_week = int(
                request.POST.get("day_of_week")
            )


            # ------------------------------------------------
            # STORE FORM DATA
            # ------------------------------------------------

            form_data = {

                "temperature":
                    temperature,

                "humidity":
                    humidity,

                "wind_speed":
                    wind_speed,

                "avg_past_consumption":
                    avg_past_consumption,

                "year":
                    year,

                "month":
                    month,

                "day":
                    day,

                "hour":
                    hour,

                "minute":
                    minute,

                "day_of_week":
                    day_of_week,

            }


            # =================================================
            # VALIDATION
            # =================================================

            if not 1 <= month <= 12:

                raise ValueError(
                    "Month must be between 1 and 12."
                )


            if not 1 <= day <= 31:

                raise ValueError(
                    "Day must be between 1 and 31."
                )


            if not 0 <= hour <= 23:

                raise ValueError(
                    "Hour must be between 0 and 23."
                )


            if minute not in [0, 30]:

                raise ValueError(
                    "Minute must be either 0 or 30."
                )


            if not 0 <= day_of_week <= 6:

                raise ValueError(
                    "Day of week must be between 0 and 6."
                )


            # ------------------------------------------------
            # BASIC NUMERIC VALIDATION
            # ------------------------------------------------

            if temperature < -100 or temperature > 100:

                raise ValueError(
                    "Please enter a realistic temperature."
                )


            if humidity < 0 or humidity > 100:

                raise ValueError(
                    "Humidity must be between 0 and 100."
                )


            if wind_speed < 0:

                raise ValueError(
                    "Wind speed cannot be negative."
                )


            if avg_past_consumption < 0:

                raise ValueError(
                    "Average past consumption cannot be negative."
                )


            if year < 2000 or year > 2100:

                raise ValueError(
                    "Please enter a valid year."
                )


            # =================================================
            # CREATE INPUT DATAFRAME
            # =================================================

            new_data = pd.DataFrame({

                "Temperature": [
                    temperature
                ],

                "Humidity": [
                    humidity
                ],

                "Wind_Speed": [
                    wind_speed
                ],

                "Avg_Past_Consumption": [
                    avg_past_consumption
                ],

                "Year": [
                    year
                ],

                "Month": [
                    month
                ],

                "Day": [
                    day
                ],

                "Hour": [
                    hour
                ],

                "Minute": [
                    minute
                ],

                "DayOfWeek": [
                    day_of_week
                ],

            })


            # =================================================
            # ENSURE FEATURE ORDER
            # =================================================

            new_data = new_data[
                features
            ]


            # =================================================
            # MAKE PREDICTION
            # =================================================

            prediction_value = model.predict(
                new_data
            )[0]


            # Convert NumPy value to normal Python float
            prediction_result = round(
                float(prediction_value),
                4
            )


            # ------------------------------------------------
            # PREVENT NEGATIVE CONSUMPTION DISPLAY
            # ------------------------------------------------

            if prediction_result < 0:

                prediction_result = 0.0


        except (
            ValueError,
            TypeError,
            KeyError
        ) as error:

            error_message = str(error)


        except Exception:

            error_message = (
                "Unable to generate the prediction. "
                "Please check your input values."
            )


    # ==========================================================
    # CONTEXT
    # ==========================================================

    context = {

        "prediction_result":
            prediction_result,

        "error_message":
            error_message,

        "form_data":
            form_data,

    }


    return render(
        request,
        "predictor/prediction.html",
        context
    )


# ==========================================================
# EVALUATION
# ==========================================================

def evaluation(request):

    metrics = evaluation_data["metrics"]


    feature_importance = (
        evaluation_data[
            "feature_importance"
        ]
    )


    actual_vs_predicted = (
        evaluation_data[
            "actual_vs_predicted"
        ]
    )


    # ======================================================
    # CONVERT DATA FOR JAVASCRIPT
    # ======================================================

    feature_importance_records = (
        feature_importance
        .to_dict(orient="records")
    )


    actual_vs_predicted_records = (
        actual_vs_predicted
        .to_dict(orient="records")
    )


    # ======================================================
    # CONTEXT
    # ======================================================

    context = {

        "metrics":
            metrics,

        "feature_importance":
            feature_importance_records,

        "actual_vs_predicted":
            actual_vs_predicted_records,

    }


    return render(
        request,
        "predictor/evaluation.html",
        context
    )