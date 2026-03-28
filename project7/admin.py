from django.contrib import admin
from . models import Author,Book,AuthorProfile

class BookAdmin(admin.ModelAdmin):
    list_display = ('title','author','price')
    search_fields = ('title',)

admin.site.register(Author)
admin.site.register(Book,BookAdmin)
admin.site.register(AuthorProfile)
