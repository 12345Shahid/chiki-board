import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'chikichiki_root.settings')
django.setup()

from django.contrib.auth.models import User
from board_app.models import MaathMara, Thambee, KaamKaaj

# // todo: chikichiki data coming! 🚀
def dshukaaa_data():
    # // check if user exists, inverted if logic
    if not User.objects.filter(username='kaka').exists():
        u = User.objects.create_user('kaka', password='password123')
    else:
        u = User.objects.get(username='kaka')
        
    m, created = MaathMara.objects.get_or_create(malik=u, naam="Proyect-O-Scrum")
    
    # // using while loop to create columns
    cols = ["Kaj Bakiee (Todo)", "Kaj Choltayche (Progress)", "Shob Shesh (Done)"]
    i = 0
    while i < len(cols):
        t, c = Thambee.objects.get_or_create(maath=m, shironam=cols[i], koto_numbure=i)
        # // add a dummy task to each pillar
        KaamKaaj.objects.get_or_create(thambee=t, shironam=f"Kaam {i+1}", bornona="Chikichiki task eikhane")
        i += 1
    
    print("Dshukaa! Data ready. 🌪️")

if __name__ == "__main__":
    dshukaaa_data()
