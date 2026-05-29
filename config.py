import os
from pathlib import Path
from dotenv import load_dotenv

basedir = Path(__file__).parent.resolve()
load_dotenv(basedir / '.env')


class Config:
    SECRET_KEY = os.environ.get('FLASK_SECRET_KEY')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or f'sqlite:///{basedir / "users.db"}'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    UPLOAD_FOLDER = str(basedir / 'uploads')
    PROCESSED_FOLDER = str(basedir / 'process_files')
    SAVED_RESULTS = str(basedir / 'saved_results')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
    
    KIMI_API_KEY = os.environ.get('KIMI_API_KEY', '')
    KIMI_API_URL = "https://api.moonshot.cn/v1/chat/completions"
    KIMI_BASE_URL = "https://api.moonshot.cn/v1"
    
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = 'Lax'
    
    RATE_LIMIT_MAX_ATTEMPTS = 5
    RATE_LIMIT_WINDOW_SECONDS = 60
    
    PDF_MAX_CONTENT_LENGTH = 100000
    
    RATING_MAPPING = {
        0: 'CCC', 1: 'B', 2: 'BB', 3: 'BBB', 
        4: 'A', 5: 'AA', 6: 'AAA'
    }
    
    FEATURE_NAMES = [
        'currentRatio', 'quickRatio', 'cashRatio', 'daysOfSalesOutstanding',
        'netProfitMargin', 'pretaxProfitMargin', 'grossProfitMargin', 'operatingProfitMargin',
        'returnOnAssets', 'returnOnCapitalEmployed', 'returnOnEquity', 'assetTurnover',
        'fixedAssetTurnover', 'debtEquityRatio', 'debtRatio', 'effectiveTaxRate',
        'freeCashFlowOperatingCashFlowRatio', 'freeCashFlowPerShare', 'cashPerShare',
        'companyEquityMultiplier', 'ebitPerRevenue', 'enterpriseValueMultiple',
        'operatingCashFlowPerShare', 'operatingCashFlowSalesRatio', 'payablesTurnover'
    ]


class DevelopmentConfig(Config):
    DEBUG = True
    ENV = 'development'


class ProductionConfig(Config):
    DEBUG = False
    ENV = 'production'


class TestingConfig(Config):
    DEBUG = True
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'


config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
