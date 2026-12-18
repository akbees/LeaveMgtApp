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

## Running Django

### To run migration

---

## running PostgreSQL

