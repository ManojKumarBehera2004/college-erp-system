from django.db import models
from django.utils import timezone

# =======================
# HOSTEL MODELS
# =======================
class HostelRoom(models.Model):
    room_number = models.CharField(max_length=10, unique=True)
    block = models.CharField(max_length=50, help_text="e.g., Block A, Boys Hostel")
    capacity = models.IntegerField(default=2)
    
    def __str__(self):
        return f"{self.block} - Room {self.room_number}"

class RoomAllocation(models.Model):
    # OneToOneField ensures a student can only have ONE room at a time
    student = models.OneToOneField('accounts.StudentProfile', on_delete=models.CASCADE, related_name='hostel_allocation')
    room = models.ForeignKey(HostelRoom, on_delete=models.CASCADE, related_name='allocations')
    allocation_date = models.DateField(default=timezone.now)
    
    def __str__(self):
        return f"{self.student.user.username} allocated to {self.room}"


# =======================
# LIBRARY MODELS
# =======================
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=20, unique=True)
    total_copies = models.IntegerField(default=1)
    available_copies = models.IntegerField(default=1)
    
    def __str__(self):
        return self.title

class BookIssue(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    student = models.ForeignKey('accounts.StudentProfile', on_delete=models.CASCADE, related_name='issued_books')
    issue_date = models.DateField(default=timezone.now)
    due_date = models.DateField()
    is_returned = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-issue_date']
    
    def save(self, *args, **kwargs):
        # Automatically handle book inventory when issued or returned
        if not self.pk: # If this is a new issue
            if self.book.available_copies > 0:
                self.book.available_copies -= 1
                self.book.save()
        else:
            # If the record is being updated (e.g., returned)
            original = BookIssue.objects.get(pk=self.pk)
            if self.is_returned and not original.is_returned:
                self.book.available_copies += 1
                self.book.save()
                
        super().save(*args, **kwargs)
        
    def __str__(self):
        return f"{self.book.title} issued to {self.student.user.username}"