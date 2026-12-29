LITTLE LEMON API
A Django back end with a menu API, a table booking API, user registration
and token login.

YOU NEED
- Python 3.13
- MySQL 8.0.11 or newer, running

SETUP
Run the commands from the project folder (the one with manage.py).

1. Get the project
   git clone https://github.com/JNevier/little-lemon-api.git
   cd little-lemon-api

2. Create and activate a virtual environment
   Mac/Linux:  python3.13 -m venv .venv
               source .venv/bin/activate
   Windows:    py -3.13 -m venv .venv
               .venv\Scripts\activate

3. Install the libraries
   pip install -r requirements.txt

   If mysqlclient fails on a Mac with the official MySQL installer, run
   these two lines, then install again:
   export PKG_CONFIG_PATH="/usr/local/mysql/lib/pkgconfig"
   export LDFLAGS="-Wl,-rpath,/usr/local/mysql/lib"

4. Create the database (inside MySQL)
   CREATE DATABASE LittleLemon;

5. Set your MySQL password in the same terminal
   Mac/Linux:               export DB_PASSWORD="your-password"
   Windows Command Prompt:  set DB_PASSWORD=your-password
   Windows PowerShell:      $env:DB_PASSWORD="your-password"

   The project logs in as root. To use another MySQL user, set DB_USER
   the same way.

6. Create the tables, run the tests and start the server
   python manage.py migrate
   python manage.py test
   python manage.py runserver

The home page is at http://127.0.0.1:8000/

API PATHS
Add these after http://127.0.0.1:8000 and keep the / at the end.

Menu (no token needed)
   /restaurant/menu/                  GET, POST
   /restaurant/menu/<id>/             GET, PUT, PATCH, DELETE

Bookings (token needed)
   /restaurant/booking/tables/        GET, POST
   /restaurant/booking/tables/<id>/   GET, PUT, PATCH, DELETE

Users
   /auth/users/                       POST (register), GET (token needed)
   /auth/token/login/                 POST
   /api-token-auth/                   POST (also returns your token, as "token")
   /auth/token/logout/                POST (token needed)

I left the menu API open on purpose, so you can test it without logging in.
The database is created on your own computer, so the menu starts empty.
Add an item first.

SAMPLE JSON
Add a menu item: POST /restaurant/menu/
   {"title": "Pasta", "price": "10.00", "inventory": 25}

Add a booking: POST /restaurant/booking/tables/
   {"name": "Maria", "no_of_guests": 4, "booking_date": "2027-01-15T19:00:00Z"}

HOW TO TEST THE BOOKINGS
1. Register: POST /auth/users/
   {"username": "maria", "password": "choose-a-password"}
   Common passwords such as password123 are rejected.
2. Log in: POST /auth/token/login/ with the same JSON.
3. Copy the auth_token value from the response.
4. Add this header to every booking request:
   Authorization: Token <auth_token>
   The word is Token, not Bearer.

TESTING WITH INSOMNIA OR BRUNO
Insomnia: use the paths, JSON and header above.
Bruno: open the little-lemon-requests folder and select the "local"
environment. Fill in "password" with one you choose. After Login, copy
auth_token into "token".

The Bruno menu requests use item 1, which only exists on a new database.
Otherwise, use the id that "Menu add" returns.
