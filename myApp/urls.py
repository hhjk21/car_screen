from django.urls import path,re_path
from myApp import views
urlpatterns =[
    # path('index/', views.index,name='index'),
    path('center/', views.center, name='center'),
    path('centerLeft1/', views.centerLeft1, name='centerLeft1'),
    path('centerLeft2/', views.centerLeft2, name='centerLeft2'),
    path('centerRight1/', views.centerRight1, name='centerRight1'),
    path('centerRight2/', views.centerRight2, name='centerRight2'),
    path('bottomLeft/', views.bottomLeft, name='bottomLeft'),
    path('bottomRight/', views.bottomRight, name='bottomRight'),
    # path('centerLeft/', views.centerLeft, name='centerLeft'),
    # path('centerRight/<int:energyType>',views.centerRight, name='centerRight'),
    # path('bottomRight/', views.bottomRight, name='bottomRight'),
    # path('login/', views.login, name='login')
]