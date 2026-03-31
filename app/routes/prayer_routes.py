from flask import Blueprint, jsonify, request, render_template
from app.models import Prayer, db

# Inisialisasi Blueprint
prayer_bp = Blueprint('prayer_bp', __name__)

@prayer_bp.route('/')
def index():
    return render_template('index.html')

@prayer_bp.route('/api/prayers', methods=['GET'])
def get_all_prayers():
    prayers = Prayer.query.all()
    output = []
    for p in prayers:
        output.append({
            'id': p.id,
            'title': p.title,
            'arabic': p.arabic_text,
            'translation': p.translation
        })
    return jsonify(output)

@prayer_bp.route('/api/prayers', methods=['POST'])
def add_prayer():
    data = request.get_json()
    new_prayer = Prayer(
        title=data['title'],
        arabic_text=data['arabic'],
        translation=data['translation'],
        category_id=data.get('category_id')
    )
    db.session.add(new_prayer)
    db.session.commit()
    return jsonify({'message': 'Doa berhasil ditambahkan!'}), 201

@prayer_bp.route('/api/prayers/<int:id>', methods=['PUT'])
def update_prayer(id):
    p = Prayer.query.get_or_404(id)
    data = request.json
    p.title = data['title']
    p.arabic_text = data['arabic']
    p.translation = data['translation']
    db.session.commit()
    return jsonify({"message": "Updated"})

@prayer_bp.route('/api/prayers/<int:id>', methods=['DELETE'])
def delete_prayer(id):
    p = Prayer.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    return jsonify({"message": "Deleted"})

@prayer_bp.route('/api/prayers/<int:id>', methods=['GET'])
def get_single_prayer(id):
    p = Prayer.query.get_or_404(id)
    return jsonify({
        'id': p.id,
        'title': p.title,
        'arabic': p.arabic_text,
        'translation': p.translation
    })

# Halaman Admin (CRUD Doa)
@prayer_bp.route('/admin')
def admin_panel():
    return render_template('admin.html')

@prayer_bp.route('/read/<int:id>')
def read_prayer(id):
    # Kita tidak perlu ambil data di sini karena akan ditarik via JavaScript di client-side
    return render_template('read.html')



