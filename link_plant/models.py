from django.db import models

# Class is a table in our db

# Profiles -> Links

class Profile(models.Model):
    BG_CHOICES = (
        ('blue', 'Blue'),
        ('green', 'Green'),
        ('red', 'Red'),
        ('yellow', 'Yellow'),
        ('purple', 'Purple'),
        ('orange', 'Orange'),
    )
    #name, slug, bg_color 
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)    
    bg_color = models.CharField(max_length=50, choices= BG_CHOICES)
    
    def __str__(self):
        return self.name

class Link(models.Model):
    # text, url, profile
    text = models.CharField(max_length=100)
    url = models.URLField()
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='links') 
    # many links can belong to one profile, if profile is deleted, delete all links that belong to it, we can access links from profile using profile.links.all()
    
    def __str__(self):
        return f"{self.text} - {self.url}"
    