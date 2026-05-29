import os
import re
from werkzeug.utils import secure_filename
from flask import current_app


class PDFProcessor:
    ALLOWED_EXTENSIONS = {'pdf'}
    
    @staticmethod
    def allowed_file(filename):
        return '.' in filename and \
               filename.rsplit('.', 1)[1].lower() in PDFProcessor.ALLOWED_EXTENSIONS
    
    @classmethod
    def save_uploaded_file(cls, file, timestamp_prefix=True):
        if not file or file.filename == '':
            raise ValueError("没有选择文件")
        
        if not cls.allowed_file(file.filename):
            raise ValueError("请上传PDF文件")
        
        filename = secure_filename(file.filename)
        
        if timestamp_prefix:
            from datetime import datetime
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{timestamp}_{filename}"
        
        upload_folder = current_app.config['UPLOAD_FOLDER']
        os.makedirs(upload_folder, exist_ok=True)
        
        filepath = os.path.join(upload_folder, filename)
        file.save(filepath)
        
        return filepath, filename
    
    @staticmethod
    def validate_pdf_file(filepath):
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"文件不存在: {filepath}")
        
        file_size = os.path.getsize(filepath)
        max_size = current_app.config.get('MAX_CONTENT_LENGTH', 16 * 1024 * 1024)
        
        if file_size > max_size:
            raise ValueError(f"文件过大，最大允许 {max_size / (1024*1024):.1f} MB")
        
        with open(filepath, 'rb') as f:
            header = f.read(4)
            if header != b'%PDF':
                raise ValueError("文件不是有效的PDF格式")
        
        return True
