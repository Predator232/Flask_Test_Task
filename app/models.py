from datetime import datetime
from app import db


class ObjectGV(db.Model):
    __tablename__ = 'object_gv'
    __table_args__ = {'schema': 'ob'}

    uid = db.Column(db.Integer, primary_key=True)
    object = db.Column(db.String, nullable=False)

    # Связь через Relationship
    gross_violations = db.relationship(
        'GrossViolation',
        secondary='ob.gross_violation_x_object',
        back_populates='objects'
    )


class GrossViolation(db.Model):
    __tablename__ = 'gross_violation'
    __table_args__ = {'schema': 'ob'}

    uid = db.Column(db.Integer, primary_key=True)
    number = db.Column(db.String, nullable=False)
    description = db.Column(db.String, nullable=False)
    note = db.Column(db.String)
    is_incident = db.Column(db.Boolean)
    is_threat = db.Column(db.Boolean)
    is_csho_notified = db.Column(db.Boolean)
    investigation_result = db.Column(db.String)
    oshs_inspection_uid = db.Column(db.Integer)
    report_uid = db.Column(db.Integer)
    gross_violation_section_uid = db.Column(db.Integer, nullable=False)

    # Связь через Relationship
    objects = db.relationship(
        'ObjectGV',
        secondary='ob.gross_violation_x_object',
        back_populates='gross_violations'
    )


class GrossViolationXObject(db.Model):
    __tablename__ = 'gross_violation_x_object'
    __table_args__ = {'schema': 'ob'}

    gross_violation_uid = db.Column(db.Integer, db.ForeignKey('ob.gross_violation.uid'), primary_key=True)
    object_gv_uid = db.Column(db.Integer, db.ForeignKey('ob.object_gv.uid'), primary_key=True)
