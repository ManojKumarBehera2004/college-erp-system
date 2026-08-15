from django.contrib import admin
from .models import HostelRoom, RoomAllocation, Book, BookIssue

# Hostel Admin
@admin.register(HostelRoom)
class HostelRoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'block', 'capacity')
    list_filter = ('block',)

@admin.register(RoomAllocation)
class RoomAllocationAdmin(admin.ModelAdmin):
    list_display = ('student', 'room', 'allocation_date')
    search_fields = ('student__user__username', 'room__room_number')

# Library Admin
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'isbn', 'total_copies', 'available_copies')
    search_fields = ('title', 'author', 'isbn')

@admin.register(BookIssue)
class BookIssueAdmin(admin.ModelAdmin):
    list_display = ('book', 'student', 'issue_date', 'due_date', 'is_returned')
    list_filter = ('is_returned', 'due_date')
    search_fields = ('student__user__username', 'book__title')