# Job Portal Management System

A web-based Job Portal Management System developed using **Python, Django, PostgreSQL, Django REST Framework, HTML, CSS, and Bootstrap**.

The application connects job seekers with recruiters. Job seekers can explore available jobs and apply for them, while recruiters can post job openings and manage applications.

## Features

### Authentication and User Management
- User registration and login.
- Role-based access for Job Seekers and Recruiters.
- Custom user model with phone number and role fields.
- Form validation and error handling.

### Job Management
- Recruiters can create and manage job postings.
- View available job opportunities.
- Search jobs.
- View detailed job descriptions.
- Recruiters can manage their own job postings.

### Application Management
- Job seekers can apply for jobs.
- Resume upload with file validation.
- View submitted applications.
- Recruiters can view applications for their jobs.
- Recruiters can update application status:
  - Pending
  - Accepted
  - Rejected
- Prevent duplicate applications for the same job.

### REST API
- Django REST Framework integration.
- Job API endpoint.
- Application API endpoint.
- View and manage application data through API endpoints.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| Django REST Framework | REST API development |
| PostgreSQL | Database |
| HTML5 | Frontend structure |
| CSS3 | Styling |
| Bootstrap | Responsive UI |
| JavaScript | Client-side validation |

## Project Structure

```text
JobPortal/
│
├── accounts/
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── jobs/
│   ├── api_urls.py
│   ├── api_views.py
│   ├── forms.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── applications/
│   ├── api_urls.py
│   ├── api_views.py
│   ├── forms.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── static/
│   ├── css/
│   └── js/
│
├── templates/
│
├── media/
├── manage.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/lohitha689/JobPortal.git
cd JobPortal
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

- Install PostgreSQL.
- Create a database named `