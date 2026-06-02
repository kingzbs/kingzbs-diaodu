import os

class Config:
    """基础配置类"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'hard-to-guess-string'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'sqlite:///' + os.path.join(os.path.abspath(os.path.dirname(__file__)), 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # 海上钻井平台特定配置
    PLATFORM_NAME = '海上钻井平台'
    SHIFT_TYPES = ['白班', '夜班', '值班', '休息']
    
    # 排班规则
    MAX_WORK_DAYS = 14  # 最大连续工作天数
    MIN_REST_DAYS = 7   # 最小休息天数
    MAX_WORK_HOURS_PER_DAY = 12  # 每日最大工作小时数
    
    # 证书类型
    CERTIFICATE_TYPES = ['BOSIET', 'HUET', 'MIST', 'OGT', '其他']
