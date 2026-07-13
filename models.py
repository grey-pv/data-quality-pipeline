from extensions import db
import uuid
from datetime import datetime



class Run(db.Model):
    __tablename__ = 'runs'
    
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    filename = db.Column(db.String, nullable= False)
    row_count = db.Column(db.Integer)
    score = db.Column(db.Float)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    metric = db.relationship('QualityMetric', backref='run', uselist=False)
    
    
class QualityMetric(db.Model):
    __tablename__ = 'quality_metrics'
    
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    runs_id = db.Column(db.String, db.ForeignKey('runs.id'), nullable=False)
    null_pct = db.Column(db.Float)
    duplicate_pct = db.Column(db.Float)
    issues = db.Column(db.JSON)
    
