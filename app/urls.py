
# from django.urls we are importing path 
from django.urls import path
from . import views

urlpatterns=[
    path("",views.homepage,name="homepage"),
    path("index/",views.index,name='index'),
    path("signin/",views.signIn,name='signin'),
    path("signup/",views.signUp,name='signup'),
    path("diet/",views.dietRender,name="diet"),
    # the two path function will handle user disease for the search 
    path("userRoles/",views.disease_detail,name="userRoles"),
    path("userRoles/<str:disease_name>/", views.disease_detail,name="userRolesDetails"),
    path("autocomplete/", views.autocomplete,name="autocomplete"),
]