# core/urls.py

from django.contrib import admin
# Make sure 'include' and 're_path' are imported
from django.urls import path, include, re_path
# Add this new import for serving the template
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),

    # This path is correct for your API
    path('api/challenges/', include('game.urls')),

    # --- ADD THIS LINE AT THE BOTTOM ---
    # This is the "catch-all" that serves your React app's main HTML file
    # for any request that doesn't match 'admin/' or 'api/'.
    re_path(r'^.*', TemplateView.as_view(template_name='index.html')),
]