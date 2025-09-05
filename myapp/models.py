from django.db import models
from django.utils import timezone

class Project(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    technology = models.CharField(max_length=20)
    image = models.ImageField(upload_to='project_images/')
    project_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    date_created = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.title

class Skill(models.Model):
    name = models.CharField(max_length=50)
    proficiency = models.IntegerField(default=50)  # percentage
    category = models.CharField(max_length=50)  # e.g., "Programming", "Design"

    def __str__(self):
        return self.name
    



class HeroSection(models.Model):
    title = models.CharField(max_length=200, help_text="Main headline (e.g., Hi, I'm Rajesh)")
    highlight = models.CharField(max_length=100, help_text="Highlighted word (e.g., Rajesh)")
    subtitle = models.CharField(max_length=200, help_text="Short description (e.g., Full Stack Developer)")
    description = models.TextField(blank=True, null=True, help_text="Extra description under subtitle")
    button_text = models.CharField(max_length=50, default="View My Work")
    button_link = models.CharField(max_length=200, default="#projects")
    image = models.ImageField(upload_to="hero/", blank=True, null=True, help_text="Upload hero/profile image")

    class Meta:
        verbose_name = "Hero Section"
        verbose_name_plural = "Hero Section"

    def __str__(self):
        return f"Hero: {self.title}"


class About(models.Model):
    title = models.CharField(max_length=50, help_text="For Eg: I am Django Developer")
    description = models.CharField(max_length=300)
    name = models.CharField(max_length=50)
    image = models.ImageField(upload_to="about/",null= True,blank= True)

    def __str__(self):
        return self.title
    
   

# class Project(models.Model):
#     title = models.CharField(max_length=200)
#     description = models.TextField()
#     tech_stack = models.CharField(max_length=200, help_text="Comma separated e.g. Django, Tailwind, JS")
#     image = models.ImageField(upload_to="projects/")
#     featured = models.BooleanField(default=False)  # To mark top projects
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.title



class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)



class Skill(models.Model):
    name = models.CharField(max_length=100, help_text="Skill name (e.g., Python, Django, React)")
    proficiency = models.IntegerField(help_text="Skill percentage (0-100)")
    icon = models.ImageField(upload_to="skills/", blank=True, null=True, help_text="Optional skill icon")

    class Meta:
        ordering = ["-proficiency"]

    def __str__(self):
        return self.name

  

class Gallery(models.Model):
    title = models.CharField(max_length=200, blank=True, null=True)
    image = models.ImageField(upload_to="gallery/")
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"Image {self.id}"
