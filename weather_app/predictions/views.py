# predictions/views.py
from django.shortcuts import render
from django.http import HttpResponse
from .forms import DateForm
import pickle
import numpy as np
from datetime import datetime

# Load the model (adjust path as necessary)
with open('weather_model.pkl', 'rb') as file:
    model = pickle.load(file)

# Your prediction function
def predict_weather(date):
    # Ensure that `date` is a datetime object
    if isinstance(date, str):  # If date is string, convert to datetime object
        date_obj = datetime.strptime(date, '%Y-%m-%d')
    else:  # If date is already a datetime.date object
        date_obj = date

    # Prepare the input features for the model
    features = np.array([[date_obj.year, date_obj.month, date_obj.day]])  # Adjust based on model features

    # Make predictions
    prediction = model.predict(features)  # This may vary depending on how the model was trained

    # Extract predictions (you may need to adjust this based on your model's output format)
    predicted_temperature = prediction[0][0]
    predicted_dew_point = prediction[0][1]
    predicted_humidity = prediction[0][2]
    predicted_wind_speed = prediction[0][3]

    # Format the forecast data
    forecast_data = {
        'temperature': f"{predicted_temperature:.2f}°C",
        'dew_point': f"{predicted_dew_point:.2f}°C",
        'humidity': f"{predicted_humidity:.2f}%",
        'wind_speed': f"{predicted_wind_speed:.2f} m/s"
    }

    return forecast_data

# View function
def prediction_view(request):
    if request.method == 'POST':
        form = DateForm(request.POST)
        if form.is_valid():
            date = form.cleaned_data['date']
            forecast_data = predict_weather(date)

            return render(request, 'result.html', {'forecast_data': forecast_data})
    else:
        form = DateForm()

    return render(request, 'index.html', {'form': form})
