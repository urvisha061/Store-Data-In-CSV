from django.shortcuts import render, redirect
from .forms import UserDataForm
import csv
import os
from django.conf import settings


def signup_view(request):
    # Define the full path for the CSV file inside the project root directory
    csv_file_path = os.path.join(settings.BASE_DIR, 'users_data.csv')

    # Check if the form is submitted
    if request.method == 'POST':
        form = UserDataForm(request.POST)

        # Validate form data
        if form.is_valid():
            # Save data into the database
            user = form.save()

            # Check whether the CSV file already exists
            file_exists = os.path.isfile(csv_file_path)

            # Open CSV file in append mode to add new data
            with open(csv_file_path, 'a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)

                # Write header only if the file is being created for the first time
                if not file_exists:
                    writer.writerow(['Name', 'Email', 'Phone'])

                # Write user data as a new row in the CSV file
                writer.writerow([
                    user.name,
                    user.email,
                    user.phone
                ])

            # Redirect to success page after successful submission
            return redirect('success')

    else:
        # If request method is GET, display empty form
        form = UserDataForm()

    # Render signup page with form
    return render(request, 'signup.html', {'form': form})


def success_view(request):
    return render(request, 'success.html')
