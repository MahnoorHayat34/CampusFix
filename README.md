# CampusFix

**Mahnoor · F24-AIA-0010**

CS3633 Web Programming · Finalterm Lab

CampusFix is a Django helpdesk for campus IT problems. Students and staff sign in to report an issue, choose a category and set its priority. Everyone who signs in can view the list. Only the person who reported a ticket can edit it.

![CampusFix ticket list showing a projector fault, slow Wi-Fi and a loose keyboard cable](screenshots/tickets.jpg)

## Reporting a problem

Sign in and choose **+ New Ticket**. Enter a title of at least five characters, describe the problem and select a category. Priority defaults to **Medium**. Django assigns the signed-in user as the reporter and records the creation time.

| Sign in | New ticket |
| --- | --- |
| ![CampusFix login page](screenshots/login.jpg) | ![New ticket form with Medium selected](screenshots/new-ticket.jpg) |

## Reviewing a ticket

Select a title to see the full description. In this example, `staff1` reported the projector fault in Room 204 and can edit it. Another user opening that edit URL receives HTTP 403.

| Ticket details | Edit ticket |
| --- | --- |
| ![Projector ticket reported by staff1](screenshots/detail.jpg) | ![Reporter editing the projector ticket](screenshots/edit-ticket.jpg) |

## Run locally on Windows

The project uses Python 3.12, Django 5.2 and PostgreSQL 18. Start PostgreSQL and open PowerShell in the folder containing `manage.py`.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

For a fresh installation, create a login role named `campusfix_app` in pgAdmin. Give it a local password and create a database named `campusfix` owned by that role. If both already exist, skip this step.

Django reads `PGDATABASE`, `PGUSER`, `PGPASSWORD`, `PGHOST` and `PGPORT` from the environment. The defaults use `campusfix_app` on `localhost` port `5432`. If PostgreSQL requires a password, set `PGPASSWORD` in your local shell before running the commands below.

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Open [Django admin](http://127.0.0.1:8000/admin/) to create the **Network** and **Hardware** categories and the regular accounts `staff1` and `student1`. The sample records in the screenshots belong to the local database. A fresh database starts with an empty ticket list.

Open [CampusFix](http://127.0.0.1:8000/) to create a ticket. Sign in as a second user to check that the same ticket is visible without an Edit link.

## Database queries

Run `.\.venv\Scripts\python.exe manage.py shell` and enter the statements in [queries.txt](queries.txt) to list high-priority tickets and count tickets in the Hardware category.
