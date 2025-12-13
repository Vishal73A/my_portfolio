import os
import django
from django.conf import settings

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_site.settings')
django.setup()

from core.models import Project
from django.test import RequestFactory
from core.views import projects

def verify():
    print("Verifying Project model...")
    project_count = Project.objects.count()
    print(f"Current project count: {project_count}")
    
    # Create a dummy project if none exist
    if project_count == 0:
        print("Creating a dummy project...")
        p = Project.objects.create(
            title="Test Project",
            description="This is a test project.",
            url="http://example.com"
        )
        print(f"Created project: {p.title}")
    
    print("\nVerifying Projects View...")
    factory = RequestFactory()
    request = factory.get('/projects/')
    response = projects(request)
    
    if response.status_code == 200:
        print("Projects view returned 200 OK")
        content = response.content.decode('utf-8')
        if "Test Project" in content:
            print("Verified: Project title found in response content.")
        else:
            print("WARNING: Project title NOT found in response content.")
    else:
        print(f"FAILED: Projects view returned {response.status_code}")

if __name__ == "__main__":
    verify()
