from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Category, Type, Area, Tile, TileUsageArea, Cart, CartItem,Color, TileOfTheMonth, PdfModel, Brands, Contact,Subcategory, BlogPost, PremiumDesign, CompletedProject
from django import forms
admin.site.register(Subcategory)
admin.site.register(Brands)
admin.site.register(PdfModel)

# Inline for CartItem to show items within a cart
class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0
    readonly_fields = ('get_subtotal_display', 'added_at')
    fields = ('tile', 'quantity', 'get_subtotal_display', 'added_at')
    verbose_name = "Cart Item"
    verbose_name_plural = "Cart Items"
    
    def get_subtotal_display(self, obj):
        if obj.tile and obj.tile.price_per_sqft:
            return f"₹{obj.get_subtotal():.2f}"
        return "₹0.00"
    get_subtotal_display.short_description = "Subtotal"

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('get_user_display', 'get_total_items', 'get_total_display', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('user__email', 'user__first_name', 'user__last_name')
    readonly_fields = ('get_total_display', 'get_total_items', 'created_at', 'updated_at')
    fields = ('user', 'get_total_display', 'get_total_items', 'created_at', 'updated_at')
    inlines = [CartItemInline]
    
    def get_user_display(self, obj):
        if obj.user:
            return obj.user.email
        return f"Anonymous Cart"
    get_user_display.short_description = "User"
    get_user_display.admin_order_field = 'user__email'
    
    def get_total_display(self, obj):
        return f"₹{obj.get_total():.2f}"
    get_total_display.short_description = "Cart Total"
    
    def get_total_items(self, obj):
        return obj.get_total_items()
    get_total_items.short_description = "Total Items"

@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('get_user_display', 'tile', 'quantity', 'get_subtotal_display', 'added_at')
    list_filter = ('added_at', 'tile__category', 'tile__material')
    search_fields = ('cart__user__email', 'tile__name')
    readonly_fields = ('get_subtotal_display', 'added_at')
    
    def get_user_display(self, obj):
        if obj.cart.user:
            return obj.cart.user.email
        return f"Anonymous ({obj.cart.session_key})"
    get_user_display.short_description = "User"
    get_user_display.admin_order_field = 'cart__user__email'
    
    def get_subtotal_display(self, obj):
        return f"₹{obj.get_subtotal():.2f}"
    get_subtotal_display.short_description = "Subtotal"

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description')
    search_fields = ('name',)
    
    def get_products_count(self, obj):
        return obj.products.count()
    get_products_count.short_description = "Products Count"


@admin.register(Tile)
class TileAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'material', 'price_per_sqft', 'stock_quantity')
    list_filter = ('category', 'material', 'finish')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'category', 'description')
        }),
        ('Technical Details', {
            'fields': ('material', 'colors','finish', 'design', 'dimensions', 'suitable_for')
        }),
        ('Pricing & Stock', {
            'fields': ('price_per_sqft', 'price_label', 'stock_quantity')
        }),
        ('Media', {
            'fields': ('image','image2','image3','image4','image5','image6','image7','image8','image9','image10')

        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
@admin.register(TileOfTheMonth)
class TileOfTheMonthAdmin(admin.ModelAdmin):
    list_display = ['story_title', 'tile', 'featured_month', 'is_active', 'view_count']
    list_filter = ['featured_month', 'is_active']
    search_fields = ['story_title', 'tile__name']
    ordering = ['-featured_month']
    
    fieldsets = (
        ('Featured Tile', {
            'fields': ('tile','catalogue', 'featured_month', 'is_active')
        }),
        ('Story & Experience', {
            'fields': ('story_title', 'story_description', 'user_experience')
        }),
        ('Visual Showcase', {
            'fields': ('showcase_image_1', 'showcase_image_2', 'showcase_image_3')
        }),
        ('SEO Metadata', {
            'fields': ('meta_title', 'meta_description', 'meta_tags'),
            'classes': ('collapse',),
        }),
        ('Statistics', {
            'fields': ('view_count',),
            'classes': ('collapse',)
        })
    )
    
    readonly_fields = ['view_count']

    def get_queryset(self, request):
        return super().get_queryset(request).select_related('tile')

@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    
@admin.register(PremiumDesign)
class PremiumDesignAdmin(admin.ModelAdmin):
    list_display = ['title', 'is_featured', 'display_order', 'is_active', 'created_at']
    list_filter = ['is_featured', 'is_active', 'created_at']
    search_fields = ['title', 'alt_text']
    list_editable = ['is_featured', 'display_order', 'is_active']
    ordering = ['display_order', '-created_at']


@admin.register(CompletedProject)
class CompletedProjectAdmin(admin.ModelAdmin):
    list_display = ['title', 'display_order', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'description']
    list_editable = ['display_order', 'is_active']
    ordering = ['display_order', '-created_at']

admin.site.register(Contact)

@admin.register(Color)
class ColorAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
