from datetime import datetime
import json
from . import db


class AnalysisSession(db.Model):
    __tablename__ = 'analysis_sessions'
    
    id = db.Column(db.String(36), primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    filename = db.Column(db.String(255), nullable=False)
    analysis_result = db.Column(db.Text, nullable=True)
    credit_evaluation = db.Column(db.Text, nullable=True)
    final_result = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def get_analysis_data(self):
        if self.analysis_result:
            return json.loads(self.analysis_result)
        return None
    
    def set_analysis_data(self, data):
        self.analysis_result = json.dumps(data)
    
    def get_evaluation_data(self):
        if self.credit_evaluation:
            return json.loads(self.credit_evaluation)
        return None
    
    def set_evaluation_data(self, data):
        self.credit_evaluation = json.dumps(data)
    
    def __repr__(self):
        return f'<AnalysisSession {self.id}>'
