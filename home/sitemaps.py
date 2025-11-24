from django.contrib.sitemaps import Sitemap
from .models import BlogPost, Tile, PdfModel
from django.urls import reverse


# Blog Sitemap
class BlogPostSitemap(Sitemap):
    changefreq = "weekly"
    priority = 0.8

    def items(self):
        return BlogPost.objects.all()

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        return reverse('blog_detail', kwargs={'slug': obj.slug})


# Tile Sitemap
class TileSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.7

    def items(self):
        return Tile.objects.all()

    def lastmod(self, obj):
        return obj.updated_at

    def location(self, obj):
        return reverse('tile_detail', kwargs={'id': obj.id})


# PDF Sitemap
class PdfSitemap(Sitemap):
    changefreq = "yearly"
    priority = 0.6

    def items(self):
        return PdfModel.objects.all()

    def lastmod(self, obj):
        return obj.uploaded_at

    def location(self, obj):
        return obj.get_absolute_url()


# Static Views Sitemap (about, tile of the month, etc.)
class StaticViewSitemap(Sitemap):
    priority = 0.5
    changefreq = 'monthly'

    def items(self):
        return [
            'home',
            'contact_form',
            'blog_list',
            'tile_of_month',
            'previous_tiles',
            'about_us',
            'pdf_list',
        ]

    def location(self, item):
        return reverse(item)
