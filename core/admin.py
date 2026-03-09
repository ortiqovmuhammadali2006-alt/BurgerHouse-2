from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import (
    Category,
    Product,
    ProductImage,
    Addintional,
    Comment,
    Person,
    Basket,
    Basket_Item,
)


admin.site.site_header = "BurgerHouse | Adminstration"
admin.site.site_title = "BurgerHouse"
admin.site.index_title = "Adminstration"
admin.site.login_template = "admin/login.html"


class ProductImageInline(admin.StackedInline):
    model = ProductImage
    extra = 1


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "preparation_time", "category", 'get_image')
    list_editable = ("category",)
    list_filter = ("category",)
    list_display_links = ("name",)
    search_fields = ("name", "description", "category__name")
    inlines = [
        ProductImageInline
    ]
    
    prepopulated_fields = {'slug': ('name',)}
        
    

    def get_image(self, obj):
        images = ProductImage.objects.filter(product=obj)
        if images:
            product_image = images[0]
            return mark_safe(f'<img src="{product_image.image.url}" style = "width: 200px" >')
        
        else:
            return "-"


admin.site.register(
    [Addintional, Category, Comment, Person, Basket, Basket_Item]
)
"category"
