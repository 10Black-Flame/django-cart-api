from django.urls import path
from. import views

urlpatterns = [
    path('add-item/', views.add_item),
    path('update-item/<int:item_id>/', views.update_item),
    path('remove-item/<int:item_id>/', views.remove_item),
    path('get-cart/', views.get_cart),
]