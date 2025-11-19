class Config:
    # Нужно добавить пароль от БД вместо password
    SQLALCHEMY_DATABASE_URI = 'postgresql+pg8000://postgres:password@localhost/test_data'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = False
