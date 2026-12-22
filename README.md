# LeaveMgtApp
A Leave Management Application

Documentation @ ./LeaveMgtAppDocumentation.pdf
ER-Diagram @ ./erD.png
video demo @ https://1drv.ms/v/c/01406354d50e794b/IQDyjtnt2VMPSYv6K1URc5YOAar_oYmZ1xBCrtiFIbNc8ck?e=CiK6BN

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
docker compose up -d
```

Open the app at `http://localhost:8000`. 
- Nginx forwards `http://localhost:8000/api/` to Django
- React UI expose to  `http://localhost:8000/ui/` to React. 
- PostgreSQL data is kept in the `postgres_data` named volume. 
- pgAdmin accessible through `http://localhost:5050` (login credentials on .env)
- Django admin accessible at `http://localhost:8000/api/admin/`

---

## Running React

---

## Django API

### Create the database tables

```sh
docker compose exec api python manage.py migrate
```

### Create an administrator Superuser
creating superuser will require input email and password!
```sh
docker compose exec api python manage.py createsuperuser
```

### Seed Demo Data

```sh
docker compose exec api python manage.py loaddata fixtures/seed_data.json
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


### Leave Management Endpoints

 _________________________________________________________________________________________________
| Method |           Endpoint            |                        Purpose                         |
| ------ | ----------------------------- | ------------------------------------------------------ |
| `GET`  | `/api/departments/`           | get list of departments                                |
| `GET`  | `/api/leave-types/`           | get list of leave types                                |
| `GET`  | `/api/managers/`              | get list of managers                                   |
| `POST` | `/api/new-leave-requests/`    | for employee to make leave request                     |
| `GET`  | `/api/leave-requests/`        | get list of leave request (for employee and manager)*  |
| `GET`  | `/api/leave-request/int:id/` | get leave request detail by id                          |
| `POST` | `/api/make-decision/`         | for manager making decision on pending request         |

list of leave request provide custom list each for employee and manager