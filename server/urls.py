from django.http import JsonResponse
from django.urls import path
from django.db import connection

def hello_api(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS messages (
                id SERIAL PRIMARY KEY,
                text VARCHAR(255)
            );
        """)
        cursor.execute("INSERT INTO messages (text) VALUES ('Hello from PostgreSQL 🚀');")
        cursor.execute("SELECT text FROM messages ORDER BY id DESC LIMIT 1;")
        row = cursor.fetchone()

    return JsonResponse({"message": row[0]})

urlpatterns = [
    path("api/hello/", hello_api),
]
