from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title='ClinicFlow API',
        default_version='v1',
        description=(
            'Backend API for ClinicFlow — a clinic workflow management system.\n\n'
            '**Roles:**\n'
            '- `patient` — can book/cancel appointments, view own records\n'
            '- `doctor`  — can confirm/complete appointments, create/update medical records\n\n'
            '**Authentication:** JWT Bearer token. Obtain a token via `POST /api/auth/login/`.'
        ),
        contact=openapi.Contact(email='admin@clinicflow.local'),
        license=openapi.License(name='MIT License'),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    # Admin
    path('admin/', admin.site.urls),

    # Auth & user management
    path('api/auth/', include('Users.urls')),

    # Appointments
    path('api/appointments/', include('appointments.urls')),

    # Medical Records
    path('api/records/', include('records.urls')),

    # API Documentation
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('api/redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]
