# Deploying to PythonAnywhere (Recommended for Django)

Because your portfolio features **image uploads** and uses a default database, **PythonAnywhere** is the best *free* choice. It preserves your files (like uploaded images) and database between restarts, unlike Render/Heroku's free tiers which wipe them.

## Step 1: Create an Account
1.  Go to [www.pythonanywhere.com](https://www.pythonanywhere.com/) and create a free "Beginner" account.

## Step 2: Upload Your Code
1.  Go to the **Consoles** tab and start a **Bash** console.
2.  Clone your code from GitHub (if you pushed it) OR upload a zip file via the **Files** tab.
    *   *Tip*: It's easiest to create a GitHub repo for this project and clone it:
        ```bash
        git clone https://github.com/yourusername/my_portfolio.git
        ```

## Step 3: Virtual Environment
In the Bash console, run:
```bash
cd my_portfolio
mkvirtualenv --python=/usr/bin/python3.10 my-virtualenv
pip install django jinja2 pillow
```

## Step 4: Web App Setup
1.  Go to the **Web** tab.
2.  Click **Add a new web app**.
3.  Click **Next**, select **Manual Configuration** (NOT the Django option), and select **Python 3.10**.
4.  Once created, scroll down to **Virtualenv** and enter the path:
    *   `/home/yourusername/.virtualenvs/my-virtualenv`

## Step 5: Configure WSGI
1.  In the **Web** tab, click on the **WSGI configuration file** link (e.g., `/var/www/yourusername_pythonanywhere_com_wsgi.py`).
2.  Delete everything and paste this (replace `yourusername` and `my_portfolio` with actual names):

```python
import os
import sys

# path to your project folder
path = '/home/yourusername/my_portfolio'
if path not in sys.path:
    sys.path.append(path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'portfolio_site.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```
3.  **Save** the file.

## Step 6: Static Files
1.  In the **Web** tab, scroll to **Static files**.
2.  Add a mapping:
    *   **URL**: `/static/`
    *   **Directory**: `/home/yourusername/my_portfolio/staticfiles`
3.  Add another mapping for media:
    *   **URL**: `/media/`
    *   **Directory**: `/home/yourusername/my_portfolio/media`

## Step 7: Finalize
1.  In the console, run:
    ```bash
    python manage.py collectstatic
    python manage.py migrate
    ```
2.  Go back to the **Web** tab and click the big green **Reload** button.
3.  Visit your site at `yourusername.pythonanywhere.com`!
