import os
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.http import JsonResponse
from django.views.generic import TemplateView
from django.views.static import serve


def health_check(_request):
    return JsonResponse({'status': 'ok', 'service': 'Dining In API'})


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/health/', health_check, name='health_check'),
    path('api/accounts/', include('accounts.urls')),
    path('api/restaurants/', include('restaurants.urls')),
    path('api/reservations/', include('reservations.urls')),
    path('api/reviews/', include('reviews.urls')),
    path('api/ai/', include('ai.urls')),
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]

FRONTEND_INDEX = os.path.join(settings.BASE_DIR, '../frontend/dist/index.html')
if os.path.isfile(FRONTEND_INDEX):
    # Catch-all to serve compiled React client frontend index.html when bundled locally
    urlpatterns += [
        re_path(r'^.*$', TemplateView.as_view(template_name='index.html')),
    ]
else:
    urlpatterns += [
        path('', health_check, name='root_health_check'),
    ]
