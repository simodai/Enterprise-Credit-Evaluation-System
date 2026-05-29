import json
from datetime import datetime
from flask import Blueprint, render_template, redirect, url_for, flash, jsonify
from models import db, AnalysisSession
from services import CreditEvaluationModel
from utils import login_required

evaluation_bp = Blueprint('evaluation', __name__)

credit_model = CreditEvaluationModel()


@evaluation_bp.route('/result/<session_id>')
@login_required
def analysis_result(session_id):
    session = AnalysisSession.query.filter_by(id=session_id).first()
    
    if not session:
        flash('会话不存在或已过期', 'error')
        return redirect(url_for('upload.upload_page'))
    
    analysis_data = session.get_analysis_data()
    return render_template('analysis_result.html', 
                         session_id=session_id,
                         analysis_data=analysis_data)


@evaluation_bp.route('/credit/<session_id>')
@login_required
def credit_evaluation(session_id):
    session = AnalysisSession.query.filter_by(id=session_id).first()
    
    if not session:
        flash('会话不存在或已过期', 'error')
        return redirect(url_for('upload.upload_page'))
    
    analysis_data = session.get_analysis_data()
    
    if not analysis_data or not analysis_data.get('extracted_data'):
        flash('分析数据不完整，无法进行评估', 'error')
        return redirect(url_for('evaluation.analysis_result', session_id=session_id))
    
    evaluation_result = credit_model.evaluate_credit(analysis_data['extracted_data'])
    session.set_evaluation_data(evaluation_result)
    db.session.commit()
    
    return render_template('credit_evaluation.html',
                         session_id=session_id,
                         analysis_data=analysis_data,
                         evaluation_result=evaluation_result)


@evaluation_bp.route('/final/<session_id>')
@login_required
def final_result(session_id):
    session = AnalysisSession.query.filter_by(id=session_id).first()
    
    if not session:
        flash('会话不存在或已过期', 'error')
        return redirect(url_for('upload.upload_page'))
    
    analysis_data = session.get_analysis_data()
    evaluation_data = session.get_evaluation_data()
    
    return render_template('final_result.html',
                         session_id=session_id,
                         analysis_data=analysis_data,
                         evaluation_data=evaluation_data,
                         filename=session.filename)


@evaluation_bp.route('/save/<session_id>')
@login_required
def save_result(session_id):
    try:
        session = AnalysisSession.query.filter_by(id=session_id).first()
        
        if not session:
            return jsonify({'success': False, 'error': '会话不存在或已过期'})
        
        analysis_data = session.get_analysis_data()
        evaluation_data = session.get_evaluation_data()
        
        return render_template('printable_report.html',
                             session_id=session_id,
                             analysis_data=analysis_data,
                             evaluation_data=evaluation_data,
                             filename=session.filename,
                             generated_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})
