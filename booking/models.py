from django.db import models

class District(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Theater(models.Model):
    name = models.CharField(max_length=100)
    district = models.ForeignKey(District, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='theaters/', blank=True, null=True)
    total_seats = models.IntegerField(default=100) 

    def __str__(self):
        return f"{self.name} ({self.district.name})"

class Movie(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    price = models.IntegerField()
    poster = models.ImageField(upload_to='posters/', blank=True, null=True)

    def __str__(self):
        return self.title

class TicketBooking(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    theater = models.ForeignKey(Theater, on_delete=models.CASCADE)
    customer_name = models.CharField(max_length=100)
    tickets_count = models.IntegerField()
    
    # EE LINE ADD CHEYYUKA
    selected_seats = models.CharField(max_length=255) 

    def __str__(self):
        return f"{self.customer_name} - {self.movie.title}"