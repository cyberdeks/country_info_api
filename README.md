Country Info API (Python)

This project is a simple desktop application built with Python that allows users to search for information about a country.

The program uses a public API to retrieve real-time data and displays the results in a graphical interface.

Features

Search for a country by name

Displays the country's capital

Shows population (formatted for readability)

Shows the region

Displays the main language

Shows the country's currency

Simple graphical interface using Tkinter

Technologies Used

Python

Tkinter

Requests

REST Countries API

How It Works

The user types the name of a country in the input field and clicks the Search button.

The application sends a request to the REST Countries API and retrieves the data in JSON format.

The program then extracts the relevant information and displays it in a message box.

Example

Example search:

Country: Brazil

Results displayed:

Capital: Brasília
Population: 214,000,000
Region: Americas
Language: Portuguese
Currency: Brazilian real

Requirements

Install the required library before running the program:

pip install requests

Running the Application

Run the Python file:

python country_search.py

API Used

REST Countries API
https://restcountries.com/

Author

Werner Krause Soares