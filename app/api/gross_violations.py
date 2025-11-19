from flask import Blueprint, jsonify
from app import db
from app.models import GrossViolation, ObjectGV
from sqlalchemy.orm import joinedload

gross_violations_bp = Blueprint('gross_violations', __name__)


@gross_violations_bp.route('/gross_violations/<int:uid>/objects_gv', methods=['GET'])
def get_objects_for_gross_violation(uid):
    # Реализация одним запросом к БД
    gross_violation = GrossViolation.query.options(
        joinedload(GrossViolation.objects)
    ).filter_by(uid=uid).first()

    if not gross_violation:
        return jsonify({'error': 'Gross violation not found'}), 404

    objects_data = [
        {
            'uid': obj.uid,
            'object': obj.object
        }
        for obj in gross_violation.objects
    ]

    return jsonify({
        'gross_violation_uid': gross_violation.uid,
        'gross_violation_number': gross_violation.number,
        'objects': objects_data
    })
