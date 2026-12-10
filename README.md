# Codeforces CodeDownloader

## Project Overview

Codeforces CodeDownloader is a web application developed using Python and Django that helps competitive programmers organize and download their accepted Codeforces solutions. Programmers often solve many problems on Codeforces and may want to keep copies of their accepted solutions for future reference, revision, or offline study. However, manually searching through submissions and downloading source code individually can be inconvenient.

This project provides a centralized interface where users can connect their Codeforces accounts using API credentials, retrieve their profile information and accepted submissions, and download their solutions in different formats. Users can also maintain personal notes for individual problems and track how many times they have downloaded their solutions.

The application uses the official Codeforces API to retrieve account and submission information. Django handles the backend operations, database management, and file generation, while JavaScript provides interactive functionality on the frontend.

The main objective of Codeforces CodeDownloader is to make managing and maintaining a personal collection of accepted programming solutions easier and more convenient.

## Distinctiveness and Complexity

Codeforces CodeDownloader is distinct from a conventional Django CRUD application because it integrates with an external competitive programming platform and processes real submission data. Rather than simply allowing users to create, read, update, and delete database records, the application combines API integration, authenticated requests, data processing, relational database management, dynamic frontend interactions, and file generation.

One of the main challenges of the project is integrating with the Codeforces API. Users provide their Codeforces handle, API key, and API secret. The application uses these credentials to generate signed API requests and retrieve information from Codeforces. This allows the application to obtain user profile information and submission history without requiring users to manually copy their submission data.

Another important part of the application is submission processing. Codeforces users may submit multiple solutions to the same problem. The application processes the retrieved submissions and identifies accepted solutions. It organizes problems using their contest ID and problem index so that different submissions for the same problem can be recognized as belonging to the same problem. This helps avoid unnecessary duplication when organizing accepted problems.

The application also handles source code returned by the Codeforces API. Since source code is handled as Base64-encoded data in the application's processing flow, it must be decoded when it is needed for display or file generation. The application uses this decoded source code to provide downloadable solution files.

Database design is another important component. The application uses three Django models: `UserInformation`, `SubmissionInformation`, and `NoteInformation`. These models establish relationships between users, their submission records, and notes associated with individual submissions. Each submission is connected to a user through a foreign key. The submission model also maintains separate counters for PDF and source-file downloads. The notes model allows users to associate personal notes with specific problems rather than keeping all notes in one unrelated collection.

JavaScript is used to make the application more interactive. It communicates with Django views through HTTP requests to perform operations such as retrieving notes and requesting file downloads. This reduces the need for unnecessary full-page reloads and allows the frontend to update relevant content dynamically.

The PDF generation feature adds further complexity. Instead of simply displaying source code in the browser, the application can generate a PDF containing the solution so that users can keep a readable offline copy. It also supports downloading source files in their original programming-language format.

The combination of external API communication, signed requests, submission filtering, Base64 decoding, relational database design, dynamic JavaScript interactions, and file generation makes this project a practical application with several connected components. These features distinguish it from a basic database-driven website.

## Features

- **Codeforces Account Integration:** Connect a Codeforces account using a handle, API key, and API secret.
- **User Profile Information:** Retrieve and display information about the connected Codeforces account.
- **Accepted Submission Retrieval:** Retrieve submission history and organize accepted problems.
- **Problem Organization:** Identify problems using their contest ID and problem index to avoid unnecessary duplication.
- **Source Code Processing:** Handle Base64-encoded source code and decode it when needed.
- **PDF Downloads:** Generate and download programming solutions as PDF files.
- **Source File Downloads:** Download the original source code as a file.
- **Download Tracking:** Maintain separate counters for PDF and source-file downloads.
- **Personal Notes:** Add and view notes associated with individual problems.
- **Interactive Frontend:** Use JavaScript and HTTP requests to communicate with Django views and update content dynamically.
- **Responsive Interface:** Use CSS to provide layouts suitable for different screen sizes.

## Technologies Used

### Backend
- Python
- Django 5.2.18
- Django ORM

### Frontend
- HTML
- CSS
- JavaScript

### External API
- Codeforces API

### Database
- SQLite

### Important Python Libraries
- `requests`: Used for HTTP communication with the Codeforces API.
- `fpdf2`: Used for generating PDF documents.
- `psycopg`: Included in the dependency list for PostgreSQL connectivity if the database configuration is changed in the future.

## Project File Structure

### Root Directory

- `manage.py`: Django's command-line utility. It is used to run the development server, apply database migrations, and execute other Django management commands.
- `requirements.txt`: Contains the Python package dependencies required by the project.
- `README.md`: Provides project documentation, installation instructions, and an explanation of the application's functionality.
- `db.sqlite3`: The local SQLite development database. This file is not required in the public repository because the database can be created using migrations.
- `test.pdf`: A temporary PDF generated during development and testing. It is not required to run the application.

### CF_CodeDownloader/

This directory contains the main Django application.

- `admin.py`: Contains the Django administration configuration.
- `apps.py`: Defines the configuration of the `CF_CodeDownloader` application.
- `models.py`: Defines the database models, including `UserInformation`, `SubmissionInformation`, and `NoteInformation`.
- `tests.py`: Contains the application's test configuration and test cases.
- `urls.py`: Defines the URL patterns that connect application URLs to their corresponding Django views.
- `views.py`: Contains the main backend functionality, including Codeforces API communication, user information processing, submission handling, PDF generation, source-file downloads, download-counter updates, and note operations.
- `__init__.py`: Marks the application directory as a Python package.

### CF_CodeDownloader/migrations/

- `0001_initial.py`: Defines the initial database migration for the application's models.
- `__init__.py`: Marks the migrations directory as a Python package.

### CF_CodeDownloader/static/CF_CodeDownloader/

This directory contains the static frontend assets.

- `inbox.js`: Contains JavaScript functionality for frontend interactions, HTTP requests to Django views, and dynamic operations.
- `style1.css`: Contains styling for application pages and interface components.
- `style2.css`: Contains additional styling for the application's layouts and components.
- `style3.css`: Contains additional CSS rules for the application's page designs and visual presentation.

### CF_CodeDownloader/templates/CF_CodeDownloader/

This directory contains the HTML templates used to render the application pages.

- `layout.html`: Provides a page layout used by the application.
- `layout1.html`: Provides an additional layout for different pages.
- `layout3.html`: Provides another layout used for different application pages.
- `login.html`: Contains the login interface.
- `registration.html`: Contains the registration interface for connecting a Codeforces account.
- `Problems.html`: Displays accepted problems and the available download and note-related actions.
- `profile.html`: Displays the connected Codeforces user's profile information.

### CS50/

This directory contains the main Django project configuration.

- `settings.py`: Contains the main Django configuration, including installed applications, middleware, database settings, templates, and static-file configuration.
- `urls.py`: Defines the main URL configuration and connects the project to the application URL patterns.
- `asgi.py`: Provides the ASGI application entry point.
- `wsgi.py`: Provides the WSGI application entry point.
- `__init__.py`: Marks the project directory as a Python package.

## Installation and Running the Project

Follow these steps to run the application locally.

### 1. Clone the repository

```bash
git clone https://github.com/alhadi1009/Codeforces-CodeDownloader.git
cd Codeforces-CodeDownloader
```
### 2. Install the dependencies

Make sure Python is installed. Then install the required packages:

```bash
python -m pip install -r requirements.txt
```
### 3. Configure Environment Variables

The application uses environment variables to keep sensitive configuration values, such as the Django secret key, outside the source code.

Create a `.env` file in the project's root directory (the same directory as `manage.py`) and add the following variable:

```env
DJANGO_SECRET_KEY=your-generated-secret-key
```

Generate a new Django secret key using the following command:

```bash
python manage.py shell -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Replace `your-generated-secret-key` with the generated key.

Make sure the `.env` file is not committed to the public GitHub repository. Each user should generate and use their own secret key.

### 4. Apply database migrations

Create the database tables using Django migrations:

```bash
python manage.py migrate
```

### 5. Start the development server

Run the following command:

```bash
python manage.py runserver
```

### 6. Open the application

Open a web browser and visit:

```text
http://127.0.0.1:8000/
```

The application should now be available locally.

## Codeforces API Configuration

To use the application's Codeforces integration, users need the following information:

- Codeforces handle
- Codeforces API key
- Codeforces API secret

Users can obtain their API credentials from their Codeforces account settings. The application uses these credentials to generate authenticated requests to the Codeforces API.

Users should never publish their API secret or other private credentials in a public repository. Anyone setting up the application should use their own Codeforces API credentials.

## Database Design

The application uses SQLite as its current database and Django's Object-Relational Mapper (ORM) to interact with database records.

The main models are:

- **UserInformation:** Stores the Codeforces handle and API credentials associated with a user.
- **SubmissionInformation:** Stores submission-related information and maintains separate PDF and source-file download counters. Each submission record is associated with a user through a foreign key.
- **NoteInformation:** Stores personal notes associated with individual submission records through a foreign key.

These relationships allow the application to organize submission information and notes according to the corresponding user and problem.

The database tables are created using Django migrations. A new installation can create its database structure by running `python manage.py migrate`.

## Future Improvements

Possible future improvements include stronger protection for stored API credentials, additional export formats, more advanced problem filtering and searching, improved pagination, and further database optimization for users with large submission histories.

## Demo Video

A demonstration of Codeforces CodeDownloader is available on YouTube.

[Watch the Project Demonstration](https://www.youtube.com/watch?v=xdITEW6pEjk)

Replace `https://www.youtube.com/watch?v=xdITEW6pEjk` with the actual YouTube video link after uploading the project demonstration.

## Author

Developed as a CS50 final project.
