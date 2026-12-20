# LeaveMgtApp
A Leave Management Application

---

# Project Stack
- Docker
- React
- Django
- PostgreSQL

---

## Get Ready to Start
- create env file
- build containers
- start docker services

---

### Create .env file

```bash
cp .env.example .env
```

Make sure the env variables are set in the .env file

---

### Build the containers from the project root

```sh
docker compose build
```

---

### Start the services from the project root

```sh
docker compose up
```

Open the app at `http://localhost:8000`. 
Nginx forwards `/api/` to Django
And `/ui/` to React. 
PostgreSQL data is kept in the `postgres_data` named volume. 

---

## Running React

---

## Django API

### Create the database tables and an administrator

```sh
docker compose exec api python manage.py migrate
```

### Create the database tables and an administrator
creating superuser will require input email and password!
```sh
docker compose exec api python manage.py createsuperuser
```

### Authentication endpoints

All endpoints are under `/api/auth/`:

 _________________________________________________________________________________________
| Method |       Endpoint        |                        Purpose                         |
| ------ | --------------------- | ------------------------------------------------------ |
| `POST` | `/api/auth/register/` | Create an employee account                             |
| `POST` | `/api/auth/login/`    | Return access and refresh tokens                       |
| `POST` | `/api/auth/refresh/`  | Rotate the refresh token and return a new access token |
| `POST` | `/api/auth/logout/`   | Revoke the authenticated user's refresh token          |


