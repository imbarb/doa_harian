# Jalankan di terminal (python manage.py shell atau python)
from app import create_app, db
from app.models import Prayer, Category

app = create_app()
with app.app_context():
    c1 = Category(name="Doa Harian")
    db.session.add(c1)
    db.session.commit()
    
    p1 = Prayer(
        title="Doa Sebelum Tidur", 
        arabic_text="بِاسْمِكَ اللّهُمَّ أَحْيَا وَأَمُوتُ", 
        translation="Dengan nama-Mu ya Allah aku hidup dan mati.",
        category_id=c1.id
    )
    db.session.add(p1)
    db.session.commit()
