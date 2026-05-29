import os
import uuid
from flask import Blueprint, render_template, request, jsonify, current_app, session
from datetime import datetime
from models import db, AnalysisSession
from services import KimiClient, PDFProcessor
from utils import login_required

upload_bp = Blueprint('upload', __name__)


@upload_bp.route('/')
@login_required
def upload_page():
    return render_template('upload.html')


@upload_bp.route('/process', methods=['POST'])
@login_required
def process_pdf():
    if 'file' not in request.files:
        return jsonify({'success': False, 'error': '没有选择文件'})
    
    file = request.files['file']
    
    try:
        filepath, filename = PDFProcessor.save_uploaded_file(file, timestamp_prefix=True)
        PDFProcessor.validate_pdf_file(filepath)
        
        session_id = str(uuid.uuid4())
        
        prompt_path = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 
            'prompt.md'
        )
        
        kimi_client = KimiClient()
        result = kimi_client.process_pdf(filepath, prompt_path)
        
        if result['success']:
            analysis_session = AnalysisSession(
                id=session_id,
                user_id=session.get('user_id'),
                filename=filename
            )
            analysis_session.set_analysis_data(result)
            db.session.add(analysis_session)
            db.session.commit()
            
            return jsonify({
                'success': True,
                'session_id': session_id,
                'message': 'PDF处理成功！'
            })
        else:
            return jsonify({
                'success': False,
                'error': result.get('error', '处理失败')
            })
    
    except ValueError as e:
        return jsonify({'success': False, 'error': str(e)})
    except Exception as e:
        current_app.logger.error(f"处理PDF时出错: {str(e)}")
        return jsonify({'success': False, 'error': '服务器处理文件时出错，请稍后重试'})
