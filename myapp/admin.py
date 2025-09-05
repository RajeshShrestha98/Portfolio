from django.contrib import admin
from .models import HeroSection,Project,Skill,About,Contact,Gallery

admin.site.register(HeroSection),

admin.site.register(Project),
admin.site.register(Contact),
admin.site.register(Skill),
admin.site.register(About),
admin.site.register(Gallery)



