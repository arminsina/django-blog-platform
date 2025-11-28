📝 Django Blog Platform

A complete Django-based blogging platform where users can register, create posts, manage their profile, and communicate with the admin through a ticketing system.
The frontend is built using HTML + CSS, and the project uses PostgreSQL as its database.

___________________________________________________________________________
![Registration Page](screenshots/Registration.png)  ![Profile Page](screenshots/Prifile.png)
![Login Page](screenshots/login.png)  ![Home Page](screenshots/Home.png)
![Admin Panel](screenshots/admin.png)
___________________________________________________________________________
✨ Main Features
👤 User Authentication

Users can register, log in, and manage their accounts.

📝 User-Generated Posts

Any authenticated user can create a new blog post.

All newly created posts are pending review.

The admin reviews each post and decides to publish or reject it.

Only published posts are visible to all users on the site.

📂 User Profile

Each user has a personal dashboard where they can:

See all posts they have created

Edit their posts

Delete their posts

🎫 Ticket System

Users can send tickets/messages to the admin.

Admin can view and respond to all tickets from the dashboard.
___________________________________________________________________________

🛠️ Technologies Used

Python 

Django 

PostgreSQL

HTML + CSS

___________________________________________________________________________

🚀 How to Run the Project

Follow these steps to run the project locally:

1️⃣ Create Virtual Environment
python -m venv .venv
source .venv/bin/activate     # macOS / Linux
.venv\Scripts\activate        # Windows

2️⃣ Install Dependencies
pip install -r requirements.txt

___________________________________________________________________________

3️⃣ Create a PostgreSQL Database

You must create:

a new PostgreSQL database

a database user with access to it

___________________________________________________________________________

4️⃣ Setting 

SECRET_KEY=your-secret-key-here

DATABASE_NAME=your_db_name
DATABASE_USER=your_user
DATABASE_PASSWORD=your_pass
DATABASE_HOST=localhost
DATABASE_PORT=5432

___________________________________________________________________________

5️⃣ Apply Migrations
python manage.py migrate

___________________________________________________________________________

6️⃣ Create Admin User
python manage.py createsuperuser

___________________________________________________________________________

7️⃣ Start the Server
python manage.py runserver

___________________________________________________________________________

Your website will be available at:

http://127.0.0.1:8000/

___________________________________________________________________________

📁 Project Structure

blog_data/
│
├── blog/
│   ├── migrations/
│   ├── static/
│   │   └── css/
│   │       ├── base.css
│       ├── create-post.css
│       ├── header.css
│       ├── index.css
│       ├── login.css
│       ├── password_change_form.css
│       ├── post-detail.css
│       ├── profile.css
│       ├── register.css
│       └── register_done.css
│
│   ├── templates/
│   │   ├── blog/
│   │   │   ├── index.html
│   │   │   ├── post-detail.html
│   │   │   ├── post-list.html
│   │   │   ├── post-search.html
│   │   │   └── profile.html
│   │   │
│   │   ├── forms/
│   │   │   ├── comment.html
│   │   │   ├── create-post.html
│   │   │   ├── delete_post.html
│   │   │   └── ticket.html
│   │   │
│   │   ├── parent/
│   │   │   └── base.html
│   │   │
│   │   └── partials/
│   │       ├── footer.html
│   │       ├── header.html
│   │       ├── latest-post.html
│   │       ├── navigation.html
│   │       └── pagination.html
│   │
│   ├── registration/
│   │   ├── edit-account.html
│   │   ├── logged_out.html
│   │   ├── login.html
│   │   ├── password_change_done.html
│   │   ├── password_change_form.html
│   │   ├── password_reset_complete.html
│   │   ├── password_reset_confirm.html
│   │   ├── password_reset_done.html
│   │   ├── password_reset_email.html
│   │   ├── password_reset_form.html
│   │   ├── register.html
│   │   └── register_done.html
│   │
│   ├── templatetags/
│   │   ├── blog_tags.py
│   │   └── __init__.py
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── media/
│   ├── account_images/
│   └── images/
│
├── MyBlogProj/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
└── requirements.txt
