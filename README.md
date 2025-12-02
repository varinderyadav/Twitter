# Twitter (Django Mini)

Small Django project implementing a minimal Twitter-like app where users can register, log in, create tweets (text + optional photo), edit and delete their own tweets, and browse/search tweets.

**Project layout (important files)**
- `manage.py`: Django management script.
- `db.sqlite3`: SQLite database used by the project.
- `djproject/`: Django project settings and global urls.
- `tweet/`: Main app containing models, views, forms, templates, and urls.

**Features**
- User registration and authentication (login/logout) using Django's auth system.
- Create tweets with `text` (max 240 chars) and optional `photo` upload.
- Edit and delete tweets (only by their owner).
- Search tweets by text via `?q=` query parameter.

Prerequisites
- Python 3.10+ (recommend 3.11)
- pip
- Virtual environment (recommended)
- Pillow (for image uploads)

Quick setup (Windows / PowerShell)

```powershell
# create virtualenv
python -m venv venv
# activate in PowerShell
.\venv\Scripts\Activate.ps1
# install dependencies (if requirements.txt exists) or at least Django + Pillow
pip install -r requirements.txt  # optional
pip install Django Pillow

# apply migrations and create superuser
python manage.py migrate
python manage.py createsuperuser

# run the development server
python manage.py runserver
```

Notes
- Media uploads are served in development via Django's `MEDIA_URL`/`MEDIA_ROOT` (see `djproject/settings.py`). Ensure the `media/` folder exists and is writable.
- If you add dependencies, include a `requirements.txt` for reproducible installs.

Models
- `tweet.models.Tweet`:
  - `user` (ForeignKey -> auth.User)
  - `text` (TextField, max_length=240)
  - `photo` (ImageField, `upload_to='photos/'`, optional)
  - `created_at` (DateTimeField, auto_now_add=True)
  - `updated_at` (DateTimeField, auto_now=True)

Endpoints (routes)

- **Admin**: `GET /admin/`
  - Django admin interface.

- **Home (tweet list)**: `GET /` (named `home`)
  - Renders the tweet list (same as `/tweet/`). Supports search via query parameter `q` (e.g. `/?q=django`).

- **Tweet list**: `GET /tweet/` (named `tweet_list`)
  - Shows all tweets ordered by `-created_at`.

- **Create tweet**: `GET /tweet/create/` (form) and `POST /tweet/create/` (submit) (named `tweet_create`)
  - Form fields: `text` (string), `photo` (file, optional).
  - Note: The view assigns `form.instance.user = request.user`. In practice you should be logged in when creating tweets; otherwise creation will fail or behave unexpectedly.
  - Example form POST (multipart/form-data): fields `text` and `photo`.

- **Edit tweet**: `GET /tweet/<pk>/edit/` and `POST /tweet/<pk>/edit/` (named `tweet_edit`)
  - Only the tweet owner can edit. The view's queryset restricts to `Tweet.objects.filter(user=request.user)`.
  - Form fields are the same as create.

- **Delete tweet**: `GET /tweet/<pk>/delete/` (confirmation) and `POST /tweet/<pk>/delete/` (named `tweet_delete`)
  - Only the tweet owner can delete. Uses `LoginRequiredMixin` and filters queryset to owner.

- **Register**: `GET /tweet/register/` and `POST /tweet/register/` (named `register`)
  - Uses `UserRegistrationForm` (extends `UserCreationForm`) with `username`, `email`, `password1`, `password2`.
  - On successful registration the view logs in the user and redirects to the tweet list.

- **Auth (login/logout, password management)**: Provided by Django at `accounts/` via `django.contrib.auth.urls`.
  - Example endpoints: `GET/POST /accounts/login/`, `GET /accounts/logout/`, password reset/change endpoints, etc.

Templates
- `djproject/templates/layout.html` — base layout.
- `tweet/templates/tweet_list.html` — list of tweets.
- `tweet/templates/tweet_form.html` — create/edit form.
- `tweet/templates/tweet_confirm_delete.html` — delete confirmation.
- `djproject/templates/registration/` — registration/login/logout templates.

Examples

- Search tweets:
  - `GET /?q=django`

- Creating a tweet (manual example using `requests` in Python):

```python
import requests

# login first using session, then post multipart form to /tweet/create/
```

Notes about authentication/permissions
- Some views (CreateView, UpdateView) in this repository rely on code-level checks (e.g., `form.instance.user = request.user` and `get_queryset()` filtering by the logged-in user) but are not all decorated with `LoginRequiredMixin`. For best behavior, use authenticated users when creating, editing, or deleting tweets. Consider adding `LoginRequiredMixin` to `TweetCreate` and `TweetEditView` for stricter enforcement.

Development suggestions
- Add a `requirements.txt` with pinned package versions (e.g., `Django`, `Pillow`).
- Add tests for create/edit/delete authorization and searching.

License / Contact
- This README is a summary of the repository contents. For questions, inspect the code in `tweet/views.py`, `tweet/urls.py`, and `tweet/models.py`.
