# Healthcare Backend System

This project implements a backend system for a healthcare application using Django and Django REST Framework (DRF). It provides secure user authentication with JWT and manages patient, doctor, and patient-doctor mapping records.

## Features

*   **User Authentication:**
    *   User registration with name, email, and password.
    *   User login to obtain JWT access and refresh tokens.
    *   JWT token refresh functionality.
*   **Patient Management:**
    *   Add new patient records (authenticated users only).
    *   Retrieve all patients created by the authenticated user.
    *   Retrieve, update, and delete specific patient records.
*   **Doctor Management:**
    *   Add new doctor records (authenticated users only).
    *   Retrieve all doctor records.
    *   Retrieve, update, and delete specific doctor records.
*   **Patient-Doctor Mapping:**
    *   Assign a doctor to a patient.
    *   Retrieve all patient-doctor mappings.
    *   Retrieve all doctors assigned to a specific patient.
    *   Remove a doctor from a patient.
*   **Database:** PostgreSQL for robust data storage.
*   **Security:** JWT authentication using `djangorestframework-simplejwt`.
*   **Configuration:** Environment variables for sensitive settings using `python-decouple`.

## Technologies Used

*   **Django:** Web framework for rapid development.
*   **Django REST Framework (DRF):** Toolkit for building Web APIs.
*   **PostgreSQL:** Relational database.
*   **djangorestframework-simplejwt:** JWT authentication for DRF.
*   **python-decouple:** For managing environment variables.

## Setup Instructions

Follow these steps to set up and run the project locally.

### 1. Clone the Repository (if applicable)

If this project is in a repository, clone it first:

```bash
git clone https://github.com/Aditya122221/Healthcare
cd healthcare_backend
```

### 2. Create a Virtual Environment and Install Dependencies

```bash
python -m venv venv
# On Windows:
./venv/Scripts/activate
# On macOS/Linux:
source venv/bin/activate

pip install django djangorestframework djangorestframework-simplejwt psycopg2-binary python-decouple
```

### 3. Database Setup (PostgreSQL)

Ensure you have a PostgreSQL server running. Create a database and a user for this project.

Example PostgreSQL commands (you might need `sudo -u postgres psql` to access the PostgreSQL prompt):
```sql
CREATE DATABASE healthcare_db;
CREATE USER healthcare_user WITH PASSWORD 'your_db_password';
ALTER ROLE healthcare_user SET client_encoding TO 'utf8';
ALTER ROLE healthcare_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE healthcare_user SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE healthcare_db TO healthcare_user;
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory of the project (where `manage.py` is located) and add the following:

```
SECRET_KEY=your_django_secret_key_here
DEBUG=True
DB_NAME=healthcare_db
DB_USER=healthcare_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432
```
*Replace `your_django_secret_key_here` with a strong, unique key (you can generate one using `python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'`).*
*Replace `your_db_password` with the actual password for your PostgreSQL `healthcare_user`.*
*Adjust `DB_PORT` if your PostgreSQL server is running on a different port (e.g., `9000` as discussed).*

### 5. Apply Migrations

```bash
python manage.py makemigrations core
python manage.py migrate
```

### 6. Create a Superuser (for Django Admin)

```bash
python manage.py createsuperuser
```
Follow the prompts to create an admin user.

### 7. Run the Development Server

```bash
python manage.py runserver
```
The API will be accessible at `http://127.0.0.1:8000/api/`.

## API Endpoints

All API endpoints are prefixed with `/api/`.

### Authentication

*   **`POST /api/auth/register/`**
    *   **Description:** Register a new user.
    *   **Request Body:** `{"name": "string", "email": "string", "password": "string"}`
    *   **Example `curl`:**
        ```bash
        curl -X POST \
          http://127.0.0.1:8000/api/auth/register/ \
          -H 'Content-Type: application/json' \
          -d '{
            "name": "Test User",
            "email": "test@example.com",
            "password": "testpassword123"
        }'
        ```

*   **`POST /api/auth/login/`**
    *   **Description:** Log in a user and return JWT tokens.
    *   **Request Body:** `{"email": "string", "password": "string"}`
    *   **Example `curl`:**
        ```bash
        curl -X POST \
          http://127.0.0.1:8000/api/auth/login/ \
          -H 'Content-Type: application/json' \
          -d '{
            "email": "test@example.com",
            "password": "testpassword123"
        }'
        ```
    *   **Response:** Returns `access` and `refresh` tokens. Use the `access` token for authenticated requests.

*   **`POST /api/auth/token/refresh/`**
    *   **Description:** Refresh an expired access token using the refresh token.
    *   **Request Body:** `{"refresh": "string"}`
    *   **Example `curl`:**
        ```bash
        curl -X POST \
          http://127.0.0.1:8000/api/auth/token/refresh/ \
          -H 'Content-Type: application/json' \
          -d '{
            "refresh": "your_refresh_token_here"
        }'
        ```

### Patient Management (Requires Authentication)

*   **`POST /api/patients/`**
    *   **Description:** Add a new patient.
    *   **Request Body:** `{"name": "string", "date_of_birth": "YYYY-MM-DD", "gender": "string", "address": "string", "phone_number": "string"}`
    *   **Example `curl`:**
        ```bash
        curl -X POST \
          http://127.0.0.1:8000/api/patients/ \
          -H 'Content-Type: application/json' \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN' \
          -d '{
            "name": "John Doe",
            "date_of_birth": "1990-01-15",
            "gender": "Male",
            "address": "123 Main St, Anytown",
            "phone_number": "555-123-4567"
        }'
        ```

*   **`GET /api/patients/`**
    *   **Description:** Retrieve all patients created by the authenticated user.
    *   **Example `curl`:**
        ```bash
        curl -X GET \
          http://127.0.0.1:8000/api/patients/ \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN'
        ```

*   **`GET /api/patients/<id>/`**
    *   **Description:** Get details of a specific patient.
    *   **Example `curl`:**
        ```bash
        curl -X GET \
          http://127.0.0.1:8000/api/patients/1/ \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN'
        ```

*   **`PUT /api/patients/<id>/`**
    *   **Description:** Update patient details.
    *   **Request Body:** `{"name": "string", "date_of_birth": "YYYY-MM-DD", "gender": "string", "address": "string", "phone_number": "string"}`
    *   **Example `curl`:**
        ```bash
        curl -X PUT \
          http://127.0.0.1:8000/api/patients/1/ \
          -H 'Content-Type: application/json' \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN' \
          -d '{
            "name": "Johnathan Doe",
            "date_of_birth": "1990-01-15",
            "gender": "Male",
            "address": "456 Oak Ave, Otherville",
            "phone_number": "555-987-6543"
        }'
        ```

*   **`DELETE /api/patients/<id>/`**
    *   **Description:** Delete a patient record.
    *   **Example `curl`:**
        ```bash
        curl -X DELETE \
          http://127.0.0.1:8000/api/patients/1/ \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN'
        ```

### Doctor Management (Requires Authentication)

*   **`POST /api/doctors/`**
    *   **Description:** Add a new doctor.
    *   **Request Body:** `{"name": "string", "specialization": "string", "phone_number": "string", "email": "string"}`
    *   **Example `curl`:**
        ```bash
        curl -X POST \
          http://127.0.0.1:8000/api/doctors/ \
          -H 'Content-Type: application/json' \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN' \
          -d '{
            "name": "Dr. Alice Smith",
            "specialization": "Cardiology",
            "phone_number": "111-222-3333",
            "email": "alice.smith@example.com"
        }'
        ```

*   **`GET /api/doctors/`**
    *   **Description:** Retrieve all doctors.
    *   **Example `curl`:**
        ```bash
        curl -X GET \
          http://127.0.0.1:8000/api/doctors/ \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN'
        ```

*   **`GET /api/doctors/<id>/`**
    *   **Description:** Get details of a specific doctor.
    *   **Example `curl`:**
        ```bash
        curl -X GET \
          http://127.0.0.1:8000/api/doctors/1/ \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN'
        ```

*   **`PUT /api/doctors/<id>/`**
    *   **Description:** Update doctor details.
    *   **Request Body:** `{"name": "string", "specialization": "string", "phone_number": "string", "email": "string"}`
    *   **Example `curl`:**
        ```bash
        curl -X PUT \
          http://127.0.0.1:8000/api/doctors/1/ \
          -H 'Content-Type: application/json' \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN' \
          -d '{
            "name": "Dr. Alice M. Smith",
            "specialization": "Pediatric Cardiology",
            "phone_number": "111-222-4444",
            "email": "alice.m.smith@example.com"
        }'
        ```

*   **`DELETE /api/doctors/<id>/`**
    *   **Description:** Delete a doctor record.
    *   **Example `curl`:**
        ```bash
        curl -X DELETE \
          http://127.0.0.1:8000/api/doctors/1/ \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN'
        ```

### Patient-Doctor Mapping (Requires Authentication)

*   **`POST /api/mappings/`**
    *   **Description:** Assign a doctor to a patient.
    *   **Request Body:** `{"patient": "integer", "doctor": "integer"}` (IDs of existing patient and doctor)
    *   **Example `curl`:**
        ```bash
        curl -X POST \
          http://127.0.0.1:8000/api/mappings/ \
          -H 'Content-Type: application/json' \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN' \
          -d '{
            "patient": 1,
            "doctor": 1
        }'
        ```

*   **`GET /api/mappings/`**
    *   **Description:** Retrieve all patient-doctor mappings.
    *   **Example `curl`:**
        ```bash
        curl -X GET \
          http://127.0.0.1:8000/api/mappings/ \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN'
        ```

*   **`GET /api/mappings/<patient_id>/doctors/`**
    *   **Description:** Get all doctors assigned to a specific patient.
    *   **Example `curl`:**
        ```bash
        curl -X GET \
          http://127.0.0.1:8000/api/mappings/1/doctors/ \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN'
        ```

*   **`DELETE /api/mappings/<id>/`**
    *   **Description:** Remove a doctor from a patient.
    *   **Example `curl`:**
        ```bash
        curl -X DELETE \
          http://127.0.0.1:8000/api/mappings/1/ \
          -H 'Authorization: Bearer YOUR_ACCESS_TOKEN'
