class Config:
    SECRET_KEY = "secret123"
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@127.0.0.1:3306/foodmini"
    SQLALCHEMY_TRACK_MODIFICATIONS = False