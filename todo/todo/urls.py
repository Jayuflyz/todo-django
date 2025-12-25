from django.contrib import admin
from django.urls import path,include
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home),
    path('signup',views.signup),
    path('loginn/',views.loginn),
    path('todopage/',views.todo),
    path('edit_todo/<int:srno>',views.editpage),
    path('delete_todo/<int:srno>',views.deletepage),
    path('signout/', views.signout, name='signout'),
]
 